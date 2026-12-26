# Outils de la porcelaine : une surface paramétrée découpée en tessons (Voronoï), chacun rigide, avec un joint entre eux.
from kit import *
def cellules(P,w,h,joint,R,per=True):
    """Tessons d'un pavé [0,w]x[0,h] ; per : la largeur boucle. Rend [(centre, polygone)]."""
    P=A(P);Q=np.concatenate([P+A([k*w,0]) for k in((-1,0,1) if per else (0,))]);out=[]
    for c in P:
        poly=[A([c[0]-w,0]),A([c[0]+w,0]),A([c[0]+w,h]),A([c[0]-w,h])] if per else [A([0,0]),A([w,0]),A([w,h]),A([0,h])]
        o=np.argsort(np.linalg.norm(Q-c,axis=1))[1:26]
        for i in o:
            n=nz(Q[i]-c);d=np.linalg.norm(Q[i]-c)/2-joint;q=[];L=len(poly)
            for k in range(L):
                a,b=poly[k],poly[(k+1)%L];x,y=(a-c)@n-d,(b-c)@n-d
                if x<=0:q.append(a)
                if x*y<0:q.append(a+(b-a)*x/(x-y))
            poly=q
            if len(poly)<3:break
        if len(poly)>2:out.append((c,A(poly)))
    return out
def tesson(poly,c,f,ep,pas=.018):
    """Un tesson posé sur la surface f(u,v)->point ; le bord est subdivisé pour suivre la courbure."""
    B=[]
    for k in range(len(poly)):
        a,b=poly[k],poly[(k+1)%len(poly)];n=max(1,int(np.linalg.norm(b-a)/pas));B+=[a+(b-a)*i/n for i in range(n)]
    B=A(B);n=len(B);c=B.mean(0);V=[f(*c)]+[f(*(c+(p-c)*k)) for k in(.36,.70,1.) for p in B];F=[]
    for i in range(n):k=(i+1)%n;F.append((0,1+i,1+k));F.append((1+i,1+n+i,1+n+k,1+k));F.append((1+n+i,1+2*n+i,1+2*n+k,1+n+k))
    V=A(V);nn=normals(V,F)
    return V,F
def semis(w,h,n,R,rel=6,per=True):
    P=R.random((n,2))*A([w,h])
    for _ in range(rel): # écarte les points qui se touchent
        for i in range(n):
            d=P-P[i];d[:,0]-=np.round(d[:,0]/w)*w if per else 0;l=np.linalg.norm(d,axis=1)+1e-6;l[i]=9;r=math.sqrt(w*h/n)*.8;m=l<r;P[i]-=(d[m]/l[m][:,None]*(r-l[m])[:,None]).sum(0)*.35
        P[:,0]=P[:,0]%w if per else np.clip(P[:,0],0,w);P[:,1]=np.clip(P[:,1],h*.02,h*.98)
    return P
def poids(b,p,seul=None):
    """Poids d'un tesson : ceux du corps en son centre, les mêmes pour tous ses sommets."""
    if seul:return seul
    d,q=b.tree.query(p,k=8);w=b.W[q].mean(0);w/=w.sum();k=np.argsort(-w)[:2]
    def f(P,W,ix):
        for i in k:W[:,i]=w[i]
    return f
def orient(V,F,dehors):
    n=normals(V,F)
    return F if (n*dehors(V)).sum()>0 else [tuple(f[::-1]) for f in F]
def casser(b,f,w,h,n,R,dehors,mat='porc',joint=.0035,ep=.006,garde=lambda c:True,bleu=lambda c:False,bone=None,per=True,cr=26,rel=6):
    k=0
    for c,poly in cellules(semis(w,h,n,R,rel=rel,per=per),w,h,joint,R,per):
        g=garde(c)
        if not g:continue
        V,F=tesson(poly,c,f,ep);F=orient(V,F,dehors);d=R.normal(0,1,3)*.0012;V=V+d
        V2,F2=bl(V,F,[sol(ep)]);b.add(V2,F2,'bleu' if bleu(c) else mat,poids(b,V.mean(0),bone),float(R.uniform(.94,1.)),cr);k+=1
    return k
def tube(b,a,c,ref,off,n=40,m=26,t0=0.,t1=1.,lis=2.):
    """Surface du corps autour d'un axe : f(arc en mètres, hauteur en mètres)."""
    a,c=A(a,float),A(c,float);ax=nz(c-a);L=np.linalg.norm(c-a);r=A(ref,float);r=nz(r-ax*(r@ax));q=np.cross(ax,r);R=np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            g=2*math.pi*i/n;t=t0+(t1-t0)*j/(m-1);h=b.bvh.ray_cast(Vector(a+ax*L*t),Vector(r*math.cos(g)+q*math.sin(g)),.34);R[i,j]=h[3] if h[0] else np.nan
    R[np.isnan(R)]=np.nanmedian(R);R=gaussian_filter(R,(lis,lis*.6),mode=('wrap','nearest'));W=2*math.pi*float(np.median(R)+off);H=L*(t1-t0)
    def f(u,v,e=0.):
        x=(u/W*n)%n;i=int(x);k=x-i;y=min(max(v/H,0),1)*(m-1);j=min(m-2,int(y));z=y-j;rr=(R[i%n,j]*(1-k)+R[(i+1)%n,j]*k)*(1-z)+(R[i%n,j+1]*(1-k)+R[(i+1)%n,j+1]*k)*z+off+e;g=2*math.pi*u/W;return a+ax*(L*t0+v)+(r*math.cos(g)+q*math.sin(g))*rr
    def dehors(P):d=P-a;return d-np.outer(d@ax,ax)
    return f,W,H,dehors
