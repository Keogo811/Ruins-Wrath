# Atelier de personnages : corps MakeHuman (CC0), coques d'armure, sculpture par champs de distance, export GLB riggé.
import bpy,bmesh,json,struct,math,sys,os
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,maximum_filter
from skimage.measure import marching_cubes
ICI=os.path.dirname(os.path.abspath(__file__));D=os.environ.get('MAKEHUMAN','makehuman/data')+'/'
A=np.array
def nz(v):v=np.asarray(v,float);return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def ss(a,b,x):x=np.clip((np.asarray(x,float)-a)/(b-a),0,1);return x*x*(3-2*x)
# ---------------------------------------------------------------- bruit
_p=np.random.RandomState(4).rand(64,64,64)
def noise(P,f=1.):
    P=np.asarray(P,float)*f+100;i=np.floor(P).astype(int);u=P-i;u=u*u*(3-2*u);r=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                r=r+_p[(i[...,0]+a)%64,(i[...,1]+b)%64,(i[...,2]+c)%64]*(u[...,0] if a else 1-u[...,0])*(u[...,1] if b else 1-u[...,1])*(u[...,2] if c else 1-u[...,2])
    return r*2-1
# ---------------------------------------------------------------- Blender : appliquer des modificateurs
def bl(V,F,mods=()):
    me=bpy.data.meshes.new('t');me.from_pydata([tuple(v) for v in V],[],[tuple(int(i) for i in f) for f in F]);me.validate();ob=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(ob)
    for t,k in mods:
        m=ob.modifiers.new(t,t)
        for a,b in k.items():setattr(m,a,b)
    dg=bpy.context.evaluated_depsgraph_get();e=ob.evaluated_get(dg);m2=e.to_mesh()
    V2=np.empty(len(m2.vertices)*3);m2.vertices.foreach_get('co',V2);F2=[tuple(p.vertices) for p in m2.polygons];e.to_mesh_clear()
    bpy.data.objects.remove(ob);bpy.data.meshes.remove(me);return V2.reshape(-1,3),F2
bev=lambda w=.0015,s=2,a=30:('BEVEL',dict(width=w,segments=s,limit_method='ANGLE',angle_limit=math.radians(a)))
sub=lambda n=1:('SUBSURF',dict(levels=n,render_levels=n))
sol=lambda t,o=1:('SOLIDIFY',dict(thickness=t,offset=o,use_even_offset=False))
dec=lambda r:('DECIMATE',dict(ratio=r))
# ---------------------------------------------------------------- corps
class Body:
    def __init__(s,targets,mod=None):
        V=[];F=[];g='';G=[]
        for l in open(D+'3dobjs/base.obj'):
            if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
            elif l[:2]=='g ':g=l.split()[1]
            elif l[:2]=='f ':F.append([int(x.split('/')[0])-1 for x in l.split()[1:]]);G.append(g)
        V=A(V)
        for t,w in targets.items():
            for l in open(D+'targets/'+t+'.target'):
                if l[0]!='#' and l.strip():i,x,y,z=l.split();V[int(i)]+=w*A([float(x),float(y),float(z)])
        V*=.1
        sk=json.load(open(D+'rigs/default.mhskel'));s.F=[f for f,g in zip(F,G) if g=='body']
        if mod:V=mod(V,lambda V,n:V[sk['joints'][sk['bones'][n]['head']]].mean(0))
        s.allV=V
        used=sorted({i for f in s.F for i in f});V[:,1]-=V[used,1].min()
        J={k:V[v].mean(0) for k,v in sk['joints'].items()};keep=['root','spine05','spine03','spine01','neck01','head']+[b+e for e in('.L','.R') for b in['clavicle','upperarm01','lowerarm01','wrist','upperleg01','lowerleg01','foot']+[f'finger{i}-{j}' for i in range(1,6) for j in(1,2,3)]]
        s.names=keep;s.idx={n:i for i,n in enumerate(keep)};B=sk['bones'];s.J={}
        def up(n):
            while n and n not in s.idx:n=B[n]['parent']
            return n or 'root'
        s.parent=[-1 if n=='root' else s.idx[up(B[n]['parent'])] for n in keep];s.head=[J[B[n]['head']] for n in keep]
        s.J={n:J[B[n]['head']] for n in B};s.T={n:J[B[n]['tail']] for n in B}
        W=np.zeros((len(V),len(keep)));w=json.load(open(D+'rigs/default_weights.mhw'))['weights']
        for n,l in w.items():
            k=s.idx[up(n)]
            for i,x in l:
                if i<len(V):W[i,k]+=x
        W/=np.maximum(W.sum(1,keepdims=True),1e-9);m={o:i for i,o in enumerate(used)};s.V=V[used];s.W=W[used];s.F=[[m[i] for i in f] for f in s.F]
        s.tree=cKDTree(s.V);s.bvh=BVHTree.FromPolygons([tuple(v) for v in s.V],s.F);s.parts=[]
        n=np.zeros_like(s.V)
        for f in s.F:
            q=np.cross(s.V[f[1]]-s.V[f[0]],s.V[f[2]]-s.V[f[0]])
            for i in f:n[i]+=q
        s.N=nz(n);s.dom=s.W.argmax(1)
        s.lk={a:sum(s.W[:,s.idx[b]] for b in s.names if b.startswith(a)) for a in('head','neck01','finger','wrist','foot','upperarm01','lowerarm01','upperleg01','lowerleg01','clavicle')}
        h=s.V[s.W[:,s.idx['head']]>.9];s.hc=A([0,(h[:,1].max()+h[:,1].min())/2,(h[:,2].max()+h[:,2].min())/2]);s.hh=h[:,1].max()-h[:,1].min();s.hb=(h.min(0),h.max(0))
        # repères des mains
        s.hand={}
        for e in'LR':
            w=s.J['wrist.'+e];b=[s.J[f'finger{i}-1.{e}'] for i in range(2,6)];d=nz(b[1]-w);ac=nz(b[0]-b[3]);ac=nz(ac-d*(ac@d));n=np.cross(d,ac)
            th=s.J[f'finger1-3.{e}']-b[0];tip=s.T[f'finger3-3.{e}']-b[1];n=n if n@(tip-d*(tip@d)+th*.3)>0 else -n
            s.hand[e]=dict(d=d,up=ac,n=n,c=np.mean(b,0))
    def add(s,V,F,mat,bone='auto',col=1.,crease=38):
        V=np.asarray(V,float);s.parts.append([V,[tuple(f) for f in F],mat,bone,np.broadcast_to(np.asarray(col,float),(len(V),)).copy(),crease]);return s
    def region(s,mask,off,mods=(),disp=None):
        """Peau d'une zone du corps, décalée le long des normales."""
        V=s.V+s.N*(off(s.V) if callable(off) else off)[...,None] if callable(off) else s.V+s.N*off
        F=[f for f in s.F if all(mask[i] for i in f)];u=sorted({i for f in F for i in f});m={o:i for i,o in enumerate(u)};V,F=bl(V[u],[[m[i] for i in f] for f in F],mods)
        if disp is not None:
            n=normals(V,F);V=V+n*disp(V)[:,None]
        return V,F
    def shell(s,a,b,ref,th,t,off=.012,thick=.004,n=(20,14),smooth=1.,mods=None,prof=None,rmax=.4,wrap=False,flare=None,plein=0,cap=None):
        """Plaque moulée : rayons depuis l'axe a->b. th=(angle0,angle1) en degrés autour de `ref` ; t=(f0,f1) bornes (nombres ou fonctions de u dans -1..1)."""
        a,b=A(a,float),A(b,float);ax=nz(b-a);L=np.linalg.norm(b-a);r=A(ref,float);r=nz(r-ax*(r@ax));q=np.cross(ax,r);nu,nt=n
        U=np.linspace(-1,1,nu+1);T=np.linspace(0,1,nt+1);R=np.zeros((nu+1,nt+1));tt=np.zeros_like(R);an=np.zeros_like(R)
        f0,f1=[(x if callable(x) else (lambda u,x=x:x)) for x in t]
        for i,u in enumerate(U):
            for j,v in enumerate(T):
                w=f0(u)+(f1(u)-f0(u))*v;g=math.radians(th[0]+(th[1]-th[0])*(u+1)/2);d=r*math.cos(g)+q*math.sin(g);h=s.bvh.ray_cast(Vector(a+ax*L*w),Vector(d),rmax);R[i,j]=h[3] if h[0] else np.nan;tt[i,j]=w;an[i,j]=g
        if np.isnan(R).any():R[np.isnan(R)]=np.nanmedian(R)
        if cap:R=np.minimum(R,cap)
        if plein:R=maximum_filter(R,size=(plein,3),mode='nearest')
        if smooth:R=gaussian_filter(R,smooth,mode=('wrap' if wrap else 'nearest','nearest'))
        UU,TT=np.meshgrid(U,T,indexing='ij');R=R+(off(UU,TT) if callable(off) else off)
        P=a+ax*(L*tt)[...,None]+(r*np.cos(an)[...,None]+q*np.sin(an)[...,None])*R[...,None]
        if flare:P=P+(r*np.cos(an)[...,None]+q*np.sin(an)[...,None])*flare(UU,TT)[...,None]
        V=P.reshape(-1,3);F=[(i*(nt+1)+j,(i+1)*(nt+1)+j,(i+1)*(nt+1)+j+1,i*(nt+1)+j+1) for i in range(nu) for j in range(nt)]
        if wrap:V,F=weld(V,F)
        s.grid=P
        return bl(V,F,mods if mods is not None else [sol(thick),bev()])
    # ------------------------------------------------------------ finition
    def export(s,path,mats,extra=(),meta=None):
        names=list(s.names);parent=list(s.parent);head=[A(h) for h in s.head]
        for n,p,h in extra:names.append(n);parent.append(names.index(p));head.append(A(h,float))
        idx={n:i for i,n in enumerate(names)};by={}
        TV=[];TF=[];o=0
        for V,F,m,b,c,cr in s.parts:
            if mats[m].get('ao',1):TV+=[tuple(v) for v in V];TF+=[tuple(i+o for i in f) for f in F];o+=len(V)
        bv=BVHTree.FromPolygons(TV,TF);rs=np.random.RandomState(1);H=nz(rs.normal(size=(20,3)))
        ntri=0
        for V,F,m,b,c,cr in s.parts:
            tri=A([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);fn=np.cross(V[tri[:,1]]-V[tri[:,0]],V[tri[:,2]]-V[tri[:,0]]);ok=np.linalg.norm(fn,axis=1)>1e-13;tri=tri[ok];fn=fn[ok];un=nz(fn);ntri+=len(tri);big=np.linalg.norm(fn,axis=1)>mats[m].get('gros',5e-5)
            # normales par sommet, séparées sur les arêtes vives
            inc=[[] for _ in V]
            for k,t in enumerate(tri):
                for i in t:inc[i].append(k)
            nb=[set() for _ in V]
            for t in tri:
                for a,b_ in((0,1),(1,2),(2,0)):nb[t[a]].add(t[b_]);nb[t[b_]].add(t[a])
            cc=math.cos(math.radians(cr));P=[];N=[];C=[];E=[];I=np.zeros_like(tri);src=[]
            for i,l in enumerate(inc):
                gr=[]
                for k in l:
                    for g in gr:
                        if un[k]@nz(g[0])>cc:g[0]=g[0]+fn[k];g[1].append(k);break
                    else:gr.append([fn[k].copy(),[k]])
                for g in [[n_,[k for k in l_ if bool(big[k])==B]] for n_,l_ in gr for B in(False,True)]:
                    if not g[1]:continue
                    j=len(P);P.append(V[i]);N.append(nz(g[0]));C.append(c[i]);src.append(i);q=np.mean([V[k]-V[i] for k in nb[i]],0)@nz(np.sum([un[k] for k in l],0)) if nb[i] else 0;mx=min((un[k]@nz(g[0]) for k in l),default=1);E.append(0. if big[g[1][0]] else float(np.clip((1-mx)*5,0,1)*(q<-1e-5)))
                    for k in g[1]:I[k][tri[k]==i]=j
            P,N,C,E=A(P),A(N),A(C),A(E)
            if mats[m].get('ao',1):
                ao=np.zeros(len(P))
                for i in range(len(P)):
                    n_=N[i];p=Vector(P[i]+n_*.0025);w=0
                    for h in H:
                        d=h if h@n_>0 else -h;w+=d@n_
                        r=bv.ray_cast(p,Vector(d),.16)
                        ao[i]+=(d@n_)*(1 if r[0] is None else min(1,(r[3]/.16)**.7))
                    ao[i]/=w
                f_=mats[m].get('aok',.78);C=C*(1-f_+f_*np.clip(ao*1.12,0,1))
            if isinstance(b,str) and b!='auto':W=np.zeros((len(P),len(names)));W[:,idx[b]]=1
            elif callable(b):W=np.zeros((len(P),len(names)));b(P,W,idx)
            else:
                d,q=s.tree.query(P,k=6);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);W=np.zeros((len(P),len(names)));W[:,:len(s.names)]=(s.W[q]*w[...,None]).sum(1)
            J=np.argsort(-W,axis=1)[:,:4];WW=np.take_along_axis(W,J,1);WW/=WW.sum(1,keepdims=True)
            g=by.setdefault(m,[[],[],[],[],[],[],0,[]]);g[0].append(P);g[1].append(N);g[2].append(C);g[3].append(J);g[4].append(WW);g[5].append(I+g[6]);g[6]+=len(P);g[7].append(E)
        buf=b'';bvw=[];acc=[]
        def put(a,ct,ty,tg=None):
            nonlocal buf
            r=a.tobytes();v=dict(buffer=0,byteOffset=len(buf),byteLength=len(r));buf+=r+b'\0'*(-len(r)%4)
            if tg:v['target']=tg
            bvw.append(v);d=dict(bufferView=len(bvw)-1,componentType=ct,count=len(a) if ty!='SCALAR' else a.size,type=ty)
            if ty=='VEC3' and tg==34962:d['min']=a.min(0).tolist();d['max']=a.max(0).tolist()
            acc.append(d);return len(acc)-1
        nodes=[];K=len(names)
        for i,n in enumerate(names):
            p=parent[i];nodes.append(dict(name=n.replace('.','_'),translation=(head[i]-(head[p] if p>=0 else 0)).tolist()))
        for i,p in enumerate(parent):
            if p>=0:nodes[p].setdefault('children',[]).append(i)
        ib=np.tile(np.eye(4,dtype=np.float32),(K,1,1))
        for i in range(K):ib[i,3,:3]=-head[i]
        pr=[];ml=[]
        for m,g in by.items():
            P,N,C,J,W,I=[np.concatenate(x) for x in g[:6]];c=np.clip(np.stack([C,C,C],1),0,1).astype(np.float32)
            at=dict(POSITION=put(P.astype(np.float32),5126,'VEC3',34962),NORMAL=put(N.astype(np.float32),5126,'VEC3',34962),COLOR_0=put(c,5126,'VEC3',34962),JOINTS_0=put(J.astype(np.uint8),5121,'VEC4',34962),_WEAR=put(np.concatenate(g[7]).astype(np.float32),5126,'SCALAR',34962),WEIGHTS_0=put(W.astype(np.float32),5126,'VEC4',34962))
            pr.append(dict(attributes=at,indices=put(I.astype(np.uint32).ravel(),5125,'SCALAR',34963),material=len(ml)));q=mats[m];h=q['c'];rgb=[((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5)]
            e=dict(name=m,doubleSided=q.get('ds',False),pbrMetallicRoughness=dict(baseColorFactor=rgb+[1],metallicFactor=q.get('m',0),roughnessFactor=q.get('r',.8)),extras=dict(k=q.get('k','')))
            if 'e' in q:e['emissiveFactor']=q['e']
            ml.append(e)
        nodes.append(dict(name='corps',mesh=0,skin=0));js=dict(asset=dict(version='2.0',generator='Ruins Wrath'),scene=0,scenes=[dict(nodes=[0,K])],nodes=nodes,meshes=[dict(primitives=pr)],materials=ml,skins=[dict(joints=list(range(K)),skeleton=0,inverseBindMatrices=put(ib,5126,'MAT4'))],accessors=acc,bufferViews=bvw,buffers=[dict(byteLength=len(buf))])
        js['scenes'][0]['extras']=dict(hand={e:{k:v.tolist() for k,v in h.items()} for e,h in s.hand.items()},tri=ntri,**(meta or {}))
        j=json.dumps(js).encode();j+=b' '*(-len(j)%4);open(path,'wb').write(struct.pack('<III',0x46546C67,2,28+len(j)+len(buf))+struct.pack('<II',len(j),0x4E4F534A)+j+struct.pack('<II',len(buf),0x004E4942)+buf);print(path,ntri,'triangles',len(buf)//1024,'Ko')
def normals(V,F):
    n=np.zeros_like(V)
    for f in F:
        q=np.cross(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])
        for i in f:n[i]+=q
    return nz(n)
def weld(V,F,e=1e-5):
    t=cKDTree(V);m=np.arange(len(V))
    for a,b in t.query_pairs(e):m[max(a,b)]=min(m[a],m[b])
    G=[]
    for f in F:
        g=[]
        for i in f:
            i=int(m[i])
            if i not in g:g.append(i)
        if len(g)>2:G.append(g)
    return V,G
# ---------------------------------------------------------------- formes
def place(P,o=(0,0,0),x=None,y=None,z=None,s=1.):
    """Repère : donner deux axes parmi x,y,z."""
    if y is None and z is None and x is None:return np.asarray(P)*s+A(o)
    if y is not None and z is not None:y=nz(y);z=nz(A(z)-y*(A(z)@y));x=np.cross(y,z)
    elif x is not None and y is not None:y=nz(y);x=nz(A(x)-y*(A(x)@y));z=np.cross(x,y)
    elif x is not None:z=nz(z);x=nz(A(x)-z*(A(x)@z));y=np.cross(z,x)
    else:
        k=y if y is not None else z;k=nz(k);h=A([0,0,1.]) if abs(k[2])<.9 else A([1.,0,0])
        return place(P,o,y=k,z=h,s=s) if y is not None else place(P,o,z=k,y=A([0,1.,0]) if abs(k[1])<.9 else A([1.,0,0]),s=s)
    return np.asarray(P)*s@np.stack([x,y,z])+A(o)
def rot(P,ax,d):
    a=math.radians(d);k=nz(ax);P=np.asarray(P,float);return P*math.cos(a)+np.cross(k,P)*math.sin(a)+np.outer(P@k,k)*(1-math.cos(a))
def box(w,h,d,b=.002,t=1.,seg=2):
    V=A([[x*w/2*(t if y>0 else 1),y*h/2,z*d/2*(t if y>0 else 1)] for x in(-1,1) for y in(-1,1) for z in(-1,1)]);F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    return bl(V,F,[bev(b,seg)] if b else [])
def lathe(pr,n=24,sx=1,sz=1,cap=True):
    """Révolution autour de Y ; pr=[(r,y)...] de bas en haut."""
    V=[];F=[];m=len(pr)
    for r,y in pr:
        for i in range(n):a=i/n*2*math.pi;V.append((math.sin(a)*r*sx,y,math.cos(a)*r*sz))
    for j in range(m-1):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if cap:F.append(tuple(range(n-1,-1,-1)));F.append(tuple((m-1)*n+i for i in range(n)))
    return A(V),F
def crv(pts,n):
    from scipy.interpolate import CubicSpline
    p=A(pts,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**.7)];return CubicSpline(d,p)(np.linspace(0,d[-1],n))
def sweep(P,rx,ry=None,n=8,up=(0,1,0),cap=True,shape=None,roll=0):
    """Section (ellipse ou `shape`) le long d'une courbe."""
    P=A(P,float);m=len(P);T=nz(np.gradient(P,axis=0));rx=np.broadcast_to(rx,(m,));ry=rx if ry is None else np.broadcast_to(ry,(m,));S=A(shape) if shape is not None else A([[math.cos(a),math.sin(a)] for a in np.linspace(0,2*math.pi,n,endpoint=False)]);n=len(S);V=[];F=[]
    up=np.broadcast_to(A(up,float),(m,3));roll=np.broadcast_to(roll,(m,))
    for i in range(m):
        x=nz(np.cross(up[i],T[i]));y=np.cross(T[i],x);c,s_=math.cos(roll[i]),math.sin(roll[i]);x,y=x*c+y*s_,y*c-x*s_
        V.append(P[i]+np.outer(S[:,0]*rx[i],x)+np.outer(S[:,1]*ry[i],y))
    V=np.concatenate(V)
    for j in range(m-1):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,(j+1)*n+k,(j+1)*n+i))
    if cap:F.append(tuple(range(n-1,-1,-1)));F.append(tuple((m-1)*n+i for i in range(n)))
    return V,F
SQ=A([[-1,-1],[1,-1],[1,1],[-1,1]])
def strap(P,w,t,N,b=.0008):
    """Sangle plate : largeur w, épaisseur t, N = direction vers l'extérieur."""
    V,F=sweep(P,w/2,t/2,shape=SQ,up=N);return bl(V,F,[bev(b,1)]) if b else (V,F)
def slab(P2,t,mods=None):
    """Contour 2D (x,y) extrudé selon z, centré."""
    n=len(P2);V=[(x,y,-t/2) for x,y in P2]+[(x,y,t/2) for x,y in P2];F=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];return bl(V,F,mods if mods is not None else [bev(.001)])
def ball(r,n=10,m=7,s=(1,1,1)):
    V,F=lathe([(r*math.sin(math.pi*k/m),-r*math.cos(math.pi*k/m)) for k in range(1,m)],n);return V*A(s),F
def torus(R,r,n=28,m=8):
    P=[(R*math.sin(a),0,R*math.cos(a)) for a in np.linspace(0,2*math.pi,n,endpoint=False)];V=[];F=[]
    for p in P:
        d=nz(p)
        for k in range(m):b=k/m*2*math.pi;V.append(A(p)+d*r*math.cos(b)+A([0,1,0])*r*math.sin(b))
    for i in range(n):
        for k in range(m):F.append((i*m+k,((i+1)%n)*m+k,((i+1)%n)*m+(k+1)%m,i*m+(k+1)%m))
    return A(V),[f[::-1] for f in F]
mir=lambda V,F:(np.asarray(V)*A([-1,1,1]),[tuple(f[::-1]) for f in F])
def join(*l):
    V=[];F=[];o=0
    for v,f in l:V.append(v);F+=[tuple(i+o for i in q) for q in f];o+=len(v)
    return np.concatenate(V),F
# ---------------------------------------------------------------- champs de distance
class S:
    ell=staticmethod(lambda P,c,r:(lambda q:(lambda k,g:k*(k-1)/(g+1e-9))(np.linalg.norm(q/A(r),axis=-1),np.linalg.norm(q/A(r)**2,axis=-1)))(P-A(c)))
    @staticmethod
    def cap(P,a,b,ra,rb=None):
        a,b=A(a,float),A(b,float);rb=ra if rb is None else rb;d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
    @staticmethod
    def box(P,c,h,r=.0):q=np.abs(P-A(c))-(A(h)-r);return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b+(a-b)*h-k*h*(1-h)
def smax(a,b,k):return -smin(-a,-b,k)
def sdf(f,lo,hi,st,ratio=1.,mods=()):
    lo,hi=A(lo,float),A(hi,float);ax=[np.arange(l,h+st,st) for l,h in zip(lo,hi)];P=np.stack(np.meshgrid(*ax,indexing='ij'),-1);d=f(P);V,F,_,_=marching_cubes(d,0,spacing=(st,)*3);V=V+lo;F=F[:,::-1]
    n=normals(V,F);e=1e-3;g=np.stack([f(V+A(x)*e)-f(V-A(x)*e) for x in((1,0,0),(0,1,0),(0,0,1))],-1)
    if (n*g).sum()<0:F=F[:,::-1]
    return bl(V,F,list(mods)+([dec(ratio)] if ratio<1 else []))

# ---------------------------------------------------------------- pièces communes
def c96(b,e):
    """Le Mauser de Low Ruins, posé dans la main `e`."""
    cm={'m_060708':'arme_noir','m_1d2127':'arme_noir','m_3f4750':'arme_acier','m_6b3a1f':'noyer','m_ffffff':'arme_acier'};V=[];by={};m='';o=0
    for l in open(ICI+'/armes/c96.obj'):
        t=l.split()
        if t[0]=='usemtl':m=cm[t[1]]
        elif t[0]=='v':V.append([float(x) for x in t[1:]])
        elif t[0]=='f':by.setdefault(m,[]).append(tuple(int(x)-1 for x in t[1:]))
    V=A(V);h=b.hand[e];up=h['up'];d=h['d'];V=(V-A([0,-.026,.036]))*1.12
    c=h['c']-d*.012+h['n']*.03-up*.004;x=np.cross(up,-d);W=V@np.stack([x,up,-d])+c
    for m,F in by.items():
        u=sorted({i for f in F for i in f});r={k:i for i,k in enumerate(u)};v,f=weld(W[u],[[r[i] for i in q] for q in F]);b.add(v,f,m,'arme'+e,1,30)
def main_(b,e,V,g=.03):
    """Objet tenu : Y = lame, Z = tranchant ; origine au centre de la poignée."""
    h=b.hand[e];y=h['up'];z=h['d'];x=np.cross(y,z);return np.asarray(V)@np.stack([x,y,z])+h['c']-z*.012+h['n']*g
def plis(b,k=1.,pts=None):
    J=b.J;pt=pts or [(J['lowerleg01.'+e],.13,1.) for e in'LR']+[(J['foot.'+e]+A([0,.09,0]),.1,1.3) for e in'LR']+[(J['lowerarm01.'+e],.1,1.) for e in'LR']+[(J['upperleg01.'+e],.13,.7) for e in'LR']+[(J['wrist.'+e],.07,.8) for e in'LR']+[(J['upperarm01.'+e],.1,.5) for e in'LR']
    def f(V):
        env=.22+sum(w*np.exp(-((np.linalg.norm(V-p,axis=1)/r)**2)) for p,r,w in pt);w=V+.03*np.stack([noise(V,7),noise(V+9,7),noise(V+17,7)],1);n=noise(w*A([1,3.1,1]),11);r=1-np.abs(n)*2.2;return k*(env*(r*.011-.003)+.0022*noise(V,9))
    return f
def rivets(b,P,N,r,mat,bone):
    for p,n in zip(P,N):
        V,F=lathe([(r,-r*.4),(r,r*.25),(r*.72,r*.62),(r*.3,r*.78)],8);b.add(place(V,p,y=n),F,mat,bone,1,60)

def anneau(b,y,off,h,t,mat,bone,n=48,cz=.02,W=None):
    """Ceinture autour du bassin ; rend une fonction angle -> (point, normale)."""
    o=A([0,y,cz]);R=[]
    for a in np.linspace(0,2*math.pi,n,endpoint=False):R.append(max((b.bvh.ray_cast(Vector(o+A([0,k,0])),Vector((math.sin(a),0,math.cos(a))),.4)[3] or .13) for k in(-h/2,0,h/2)))
    R=gaussian_filter(A(R),1.5,mode='wrap')+off;an=np.linspace(0,2*math.pi,n,endpoint=False);D_=np.stack([np.sin(an),0*an,np.cos(an)],1);V=[];F=[]
    for r,dy in((R,-h/2),(R+t,-h/2),(R+t,h/2),(R,h/2)):V.append(o+D_*r[:,None]+A([0,dy,0]))
    for j in range(4):
        for i in range(n):k=(i+1)%n;F.append((j*n+i,j*n+k,((j+1)%4)*n+k,((j+1)%4)*n+i))
    if mat:v,f=bl(np.concatenate(V),F,[bev(.0012,1)]);b.add(v,f,mat,bone)
    return lambda a:(o+A([math.sin(math.radians(a)),0,math.cos(math.radians(a))])*np.interp(a%360,np.linspace(0,360,n,endpoint=False),R+t,period=360),A([math.sin(math.radians(a)),0,math.cos(math.radians(a))]))
def lames(b,p,n,up,w0,w1,N,h,arc,mat,cord,bone,tilt=0.,pas=.86,liens=5,ep=.0035,bout=None,courbe=0.):
    """Panneau de lames lacées qui pend depuis p. arc = flèche latérale, tilt = évasement par lame (degrés)."""
    up=nz(up);n=nz(A(n)-up*(A(n)@up));x=np.cross(up,n);o=A(p,float);a=tilt
    for i in range(N):
        d=-up*math.cos(math.radians(a))+n*math.sin(math.radians(a));nn=n*math.cos(math.radians(a))+up*math.sin(math.radians(a));w=w0+(w1-w0)*i/max(1,N-1);U=np.linspace(-1,1,9);V=[];F=[]
        S_=lambda u,v:o+x*(u*w/2)+d*(v*h+(courbe*(1-u*u) if v>.9 else 0))-nn*(arc*u*u)+nn*(.0035*v)
        T_=(0,.12,.86,1)
        for u in U:
            for v in T_:V.append(S_(u,v))
        for q in range(8):
            for r in range(3):F.append((q*4+r,q*4+r+1,(q+1)*4+r+1,(q+1)*4+r))
        v,f=bl(V,F,[sol(ep),bev(.001,2,50)]);b.add(v,f,mat if not(bout and i==N-1) else bout,bone)
        for q in range(liens): # lacets doubles
            u=-1+2*(q+.5)/liens
            for du in(-.0045,.0045):
                a_=S_(u,.30)+x*du+nn*(ep+.0004);c_=S_(u,.98)+x*du+nn*(ep+.0012);e_=S_(u,1.10)+x*du+nn*(ep*.3);v,f=sweep([a_-nn*.003,a_+d*.003,(a_+c_)/2+nn*.0008,c_,e_],.0021,.0013,5,up=nn);b.add(v,f,cord,bone,1,70)
        o=o+d*h*pas-nn*.0012;a+=tilt
    return o
def drape(b,at,y,a0,a1,L,ev,plis_,mat,poids,n=60,m=16,t=.003,back=0.):
    V=[];F=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n;p,d=at(a);l=L((i/n)*2-1)
        for j in range(m+1):q=j/m;V.append(p+d*(ev(q,a)+plis_(i/n,q)-.004)+A([0,y-p[1]-q*l,-back*q*q]))
    for i in range(n):
        for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
    v,f=bl(V,F,[sol(t)]);b.add(v,f,mat,poids,1,75)
def jupe(b,yb,k=.62,l=.6,f=.045,cz=0.):
    """Avant et côtés : cuisses. Arrière : os de robe, animés par inertie."""
    def w(P,W,ix):
        q=np.clip((yb-P[:,1])/l,0,1);lf=ss(-f,f,P[:,0]);ar=ss(.0,.78,-(P[:,2]-cz)/(np.hypot(P[:,0],P[:,2]-cz)+1e-6)) if 'robe1' in ix else 0*q
        tj=q**1.3*k*(1-ar);tr=np.minimum(1,q*2.2)*ar;m=ss(.42,.75,q);W[:,ix['root']]=np.maximum(1-tj-tr,0);W[:,ix['upperleg01.L']]=tj*lf;W[:,ix['upperleg01.R']]=tj*(1-lf)
        if 'robe1' in ix:W[:,ix['robe1']]=tr*(1-m);W[:,ix['robe2']]=tr*m
    return w
robe_os=lambda yb,l,z=-.10:[('robe1','root',A([0,yb,z])),('robe2','robe1',A([0,yb-l*.52,z-.06]))]
def bouche(b,e=None):
    e=e or 'L';h=b.hand[e];up=h['up'];d=h['d'];c=h['c']-d*.012+h['n']*.03-up*.004;p=(A([0,.074,-.26])-A([0,-.026,.036]))*1.12;return ['arme'+e,(c+np.cross(up,-d)*p[0]+up*p[1]-d*p[2]).tolist(),d.tolist()]
def surface_(VF):
    bv=BVHTree.FromPolygons([tuple(v) for v in VF[0]],[tuple(f) for f in VF[1]])
    def on(x,y,e=.001,d=(0,0,-1),z=.5):
        r=bv.ray_cast(Vector((x,y,z)),Vector(d));return A(r[0])+A(r[1])*e*(1 if r[1].z>0 else -1)
    return on

# ---------------------------------------------------------------- équipement
def arme(b,fic,pose_,bone,ech=1.,ratio=.35):
    """Arme de Low Ruins (obj) ; pose_ : sommets -> monde. Canon vers -Z, haut +Y."""
    V=[];by={}
    for l in open(f'{ICI}/armes/{fic}.obj'):
        t=l.split()
        if not t:continue
        if t[0]=='usemtl':h=t[1][2:];r_,g_,b_=[int(h[i:i+2],16) for i in(0,2,4)];m='noyer' if r_>b_*1.5 and r_>50 else 'arme_noir' if r_+g_+b_<130 else 'arme_acier'
        elif t[0]=='v':V.append([float(x) for x in t[1:]])
        elif t[0]=='f':by.setdefault(m,[]).append(tuple(int(x)-1 for x in t[1:]))
    V=A(V)*ech
    for m,F in by.items():
        u=sorted({i for f in F for i in f});r={k:i for i,k in enumerate(u)};v,f=weld(V[u],[[r[i] for i in q] for q in F])
        if ratio<1:v,f=bl(v,f,[dec(ratio)])
        b.add(pose_(v),f,m,bone,1,32)
def gbox(w,h,d,nx=8,ny=1,b_=.006):
    """Boîte quadrillée en x et y : peut se cintrer."""
    xs=np.linspace(-w/2,w/2,nx+1);ys=np.linspace(-h/2,h/2,ny+1);V=[];F=[];n=(nx+1)*(ny+1)
    for z in(-d/2,d/2):
        for x in xs:
            for y in ys:V.append((x,y,z))
    I=lambda k,i,j:k*n+i*(ny+1)+j
    for i in range(nx):
        for j in range(ny):F+=[(I(0,i,j),I(0,i,j+1),I(0,i+1,j+1),I(0,i+1,j)),(I(1,i,j),I(1,i+1,j),I(1,i+1,j+1),I(1,i,j+1))]
        F+=[(I(0,i,0),I(0,i+1,0),I(1,i+1,0),I(1,i,0)),(I(0,i,ny),I(1,i,ny),I(1,i+1,ny),I(0,i+1,ny))]
    for j in range(ny):F+=[(I(0,0,j),I(1,0,j),I(1,0,j+1),I(0,0,j+1)),(I(0,nx,j),I(0,nx,j+1),I(1,nx,j+1),I(1,nx,j))]
    return bl(V,F,[bev(b_,2,50)] if b_ else [])
def cintre(V,R,o,s=1.,tilt=0.):
    """Enroule un plan (x, y, z vers l'extérieur) sur un cylindre vertical de rayon R ; s=-1 pour le dos."""
    V=np.asarray(V,float);a=V[:,0]/R;P=np.stack([(R+V[:,2])*np.sin(a),V[:,1],(R+V[:,2])*np.cos(a)-R],1);t=math.radians(tilt);P=np.stack([P[:,0],P[:,1]*math.cos(t)-P[:,2]*math.sin(t),P[:,1]*math.sin(t)+P[:,2]*math.cos(t)],1)
    return P*A([s,1,s])+A(o)
def chargeur(L=.17,w=.024,d=.056,c=.35):
    """Chargeur courbe vu debout, Y vers le haut ; rend [(VF, matière)]."""
    q=[(0,-L/2+L*t,c*L*(t-.5)**2-.0) for t in np.linspace(0,1,8)];S=A([[-1,-1],[1,-1],[1,1],[-1,1]])
    V,F=sweep(q,w/2,d/2,shape=S,up=(0,0,1));o=[(bl(V,F,[bev(.0025,2)]),'arme_noir')]
    for z in(-.25,.25):V,F=sweep([(p[0]+0,p[1],p[2]+z*d) for p in q[1:-1]],w/2+.0012,.0022,shape=S,up=(0,0,1));o.append(((V,F),'arme_noir'))
    b=box(w*1.18,.010,d*1.12,.002);e=A(q[0]);o.append(((b[0]+e,b[1]),'arme_acier'));return o
def cartouche(L=.036,r=.0052):
    """Cartouche debout : douille puis ogive."""
    return [(lathe([(r*1.08,0),(r*1.08,.0016),(r*.9,.0022),(r,.0032),(r,L*.62),(r*.82,L*.70)],8),'laiton'),(lathe([(r*.80,L*.68),(r*.78,L*.80),(r*.5,L*.94),(r*.12,L)],8,cap=True),'cuivre')]
def couteau(L=.15,w=.028):
    """Couteau dans son étui, manche vers +Y, à plat sur XY."""
    o=[(slab([(-w/2,.0),(w/2,.0),(w/2,-L*.78),(0,-L),(-w/2,-L*.80)],.011,[bev(.002,2)]),'cuir')];b=box(w*1.5,.008,.018,.002);o.append(((b[0]+A([0,.006,0]),b[1]),'arme_acier'));l=lathe([(.010,.010),(.0115,.03),(.0100,.055),(.0118,.082),(.0095,.094),(.004,.096)],12,1,.8);o.append((l,'gomme'))
    for y in(-L*.25,-L*.6):b=box(w*1.14,.012,.014,.0015);o.append(((b[0]+A([0,y,0]),b[1]),'sangle'))
    return o
def poser_(b,L,f,bone,cr=40):
    for (v,f_),m in L:b.add(f(np.asarray(v)),f_,m,bone,1,cr)
def bottine(b,e,a,k,ov,cx,z0,z1,mat,sem,haut=.42,l=1.,bout=0.,oct=.0075,ratio=.5):
    """Botte réaliste : coup de pied, bout renforcé, semelle débordante à talon marqué."""
    L=z1-z0;s=1 if a[0]>0 else -1;hx=a[0]*.8+cx*.2;G=.017
    def forme(P):
        q=S.cap(P,a+A([0,.01,0]),(cx,.074,z0+L*.56),.047*l,.036*l);q=smin(q,S.cap(P,(cx,.066,z0+L*.52),(cx+s*.003,.055,z1-.040),.040*l,.031*l),.045);q=smin(q,S.ell(P,(cx+s*.002,.052,z1-.046),(.043*l,.027+bout*.004,.050)),.02);q=smin(q,S.cap(P,(hx,.062,z0+.040),(cx,.055,z0+L*.5),.034*l,.034*l),.04)
        q=smin(q,S.cap(P,a+A([0,.0,-.004]),a+(k-a)*haut,.045*l,.058*l),.035)
        if bout:q=smin(q,S.cap(P,(cx+s*.003,.058,z1-.020),(cx+s*.003,.082,z1+.020),.020,.006),.022)
        P2=P*A([1,0,1]);fp=np.minimum(S.cap(P2,(hx,0,z0+.030),(hx*.5+cx*.5,0,z0+L*.45),.035*l,.034*l),smin(S.cap(P2,(hx*.5+cx*.5,0,z0+L*.45),(cx+s*.004,0,z0+L*.74),.034*l,.047*l),S.cap(P2,(cx+s*.004,0,z0+L*.74),(cx+s*.003,0,z1-.034),.047*l,.034*l),.01));q=smin(q,np.maximum(fp,np.abs(P[...,1]-.034)-.020),.022)
        r=1-np.abs(noise(P*A([1,2.6,1]),15))*2;q=q-.0035*r*np.exp(-((P[...,1]-a[1]-.01)/.045)**2);return smax(q,G-P[...,1],.004)
    V,F=sdf(forme,(cx-.10,.02,z0-.05),(cx+.10,a[1]+np.linalg.norm(k-a)*haut+.07,z1+.05),oct,ratio)
    w=lambda P,W,ix:(W.__setitem__((slice(None),ix['foot.'+e]),1-ss(a[1]-.01,a[1]+.05,P[:,1])),W.__setitem__((slice(None),ix['lowerleg01.'+e]),ss(a[1]-.01,a[1]+.05,P[:,1])));b.add(V,F,mat,w)
    # contour de semelle : talon, cambrure, avant-pied
    T=[(0,-.010),(.024,-.006),(.039*l,.016),(.041*l,.060),(.038*l,.10),(.040*l,L*.52),(.053*l,L*.70),(.052*l,L*.86),(.037*l,L*.985),(.012,L+.016)]
    c_=lambda z:hx+(cx+s*.004-hx)*ss(.05,L*.6,z);ri=[(c_(z)+x,z0+z-.002) for x,z in T];le=[(c_(z)-x,z0+z-.002) for x,z in T[::-1]];pts=gaussian_filter(crv([(x,0,z) for x,z in ri+le],54)[:,[0,2]],(1,0))
    def sl(P2,y0,y1):
        v,f=slab([(x,-z) for x,z in P2],y1-y0,[bev(.002,2)]);v=np.stack([v[:,0],v[:,2]+(y0+y1)/2,-v[:,1]],1);return v,f
    b.add(*sl(pts,.008,.023),sem,'foot.'+e);tal=pts[(pts[:,1]<z0+.072)];av=pts[(pts[:,1]>z0+.118)]
    for q in(tal,av):
        if len(q)>4:b.add(*sl(q,.0,.0095),sem,'foot.'+e)
    return V,F

def os_armes(b,gR=.03,gL=.03):
    r=[]
    for e,g in(('R',gR),('L',gL)):h=b.hand[e];r.append(('arme'+e,'wrist.'+e,h['c']-h['d']*.012+h['n']*g))
    return r
