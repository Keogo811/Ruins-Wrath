# Saturne : un vieux dieu affamé. Son ventre est une cage, et elle est pleine.
import sys;sys.path.insert(0,'/home/claude/perso')
from pose import *
R=np.random.RandomState(21)
def vieux():
    t={M+'caucasian-male-old':1,M+'universal-male-old-minmuscle-minweight':.75,M+'universal-male-old-averagemuscle-minweight':.25,M+'height/male-old-minmuscle-minweight-maxheight':.6}
    def mod(V,J):
        for e,s in(('L',1),('R',-1)):
            a,w=J(V,'upperarm01.'+e),J(V,'wrist.'+e);d=nz(w-a);L=np.linalg.norm(w-a);q=V-a;t_=q@d;r=np.linalg.norm(q-t_[:,None]*d,axis=1);k=(V[:,0]*s>a[0]*s-.02)&(r<.16+.10*(t_>L))&(t_>0);V=np.where(k[:,None],V+d*(.34*np.minimum(t_,L))[:,None],V)
            w=J(V,'wrist.'+e);f=(V-w)@d;m=k&(f>-.01);V=np.where(m[:,None],w+(V-w)*(1+.42*ss(-.01,.04,f))[:,None],V)
        h=J(V,'upperleg01.L')[1];y=V[:,1];V[:,1]=np.where(y<h,h+(y-h)*1.10,y);return V
    return Body(t,mod)
b=vieux();b.parts=[];V0=b.V.copy();W0=b.W.copy();T0=cKDTree(V0);hc=b.hc.copy();J0={k:v.copy() for k,v in b.J.items()}
# la bouche s'ouvre : la mâchoire tourne sous l'oreille
mo=(J0['oris05'][1]+J0['oris01'][1])/2 if 'oris01' in J0 else hc[1]-.075;gd=hc+A([0,-.030,-.005]);w=b.lk['head']*ss(mo+.003,mo-.005,b.V[:,1])*ss(gd[2]-.01,gd[2]+.05,b.V[:,2]);w=np.maximum(w,.55*b.lk['neck01']*ss(gd[2],gd[2]+.05,b.V[:,2])*ss(mo-.12,mo-.03,b.V[:,1]))
def tourner(P,k,d):
    a=np.radians(d)*k;q=P-gd;return np.stack([P[:,0],gd[1]+q[:,1]*np.cos(a)-q[:,2]*np.sin(a),gd[2]+q[:,1]*np.sin(a)+q[:,2]*np.cos(a)],1)
b.V=tourner(b.V,w,40)+np.outer(w,A([0,-.022,.0]));up_=b.lk['head']*ss(mo-.001,mo+.010,b.V[:,1])*np.exp(-((V0[:,1]-mo-.010)/.020)**2)*ss(gd[2]+.02,gd[2]+.07,V0[:,2]);b.V[:,1]+=.012*up_
# creuser : orbites, joues, côtes
hz=J0['eye.L'] if 'eye.L' in J0 else hc+A([.032,.012,.07]);
for s in(1,-1):
    e=A([s*abs(hz[0]),hz[1],hz[2]]);b.V[:,2]-=.014*np.exp(-(((V0-e)*A([1,1.2,.6])/.024)**2).sum(1));c=A([s*.052,mo+.02,hc[2]+.055]);b.V-=np.outer(.012*np.exp(-(((V0-c)/.026)**2).sum(1)),A([s,0,.2]))
b.N=normals(b.V,b.F)
arm=sum(b.lk[k] for k in('upperarm01','lowerarm01','wrist','finger'));yr,ys=J0['upperleg01.L'][1]+.06,J0['spine01'][1]-.02
ven=(V0[:,1]>yr+.03+.02*noise(V0,14))&(V0[:,1]<ys-.02+.03*noise(V0+5,12))&(V0[:,2]>-.035)&(arm<.2)
Vr,Fr=b.region(~ven,0.,[]) ;peau_rest=None
# ---------------- pose
rots={'root':[((1,0,0),74)],'spine05':[((1,0,0),-8)],'spine03':[((1,0,0),10),((0,1,0),-10)],'spine01':[((1,0,0),12),((0,1,0),-10)],'neck01':[((1,0,0),-42)],'head':[((1,0,0),-36),((0,0,1),-7)],
 'upperleg01.L':[((1,0,0),-122),((0,0,1),16)],'lowerleg01.L':[((1,0,0),118)],'foot.L':[((1,0,0),34)],'upperleg01.R':[((1,0,0),-74),((0,0,1),-14)],'lowerleg01.R':[((1,0,0),92)],'foot.R':[((1,0,0),30)],
 'upperarm01.L':[((1,0,0),-112),((0,0,1),-22)],'lowerarm01.L':[((1,0,0),22)],'wrist.L':[((1,0,0),-46)],
 'upperarm01.R':[((1,0,0),-118),((0,0,1),-26)],'lowerarm01.R':[((1,0,0),-92),((0,1,0),-34)],'wrist.R':[((1,0,0),10),((0,0,1),-20)]}
for e in'LR':
    for i in(2,3,4,5):
        for j in(1,2):rots[f'finger{i}-{j}.{e}']=[(b.hand[e]['up'],(1 if e=='L' else -1)*(-22 if e=='L' else -44))]
# cinématique inverse : la main gauche au sol, la droite devant la bouche
from scipy.optimize import minimize
def fk(ro):
    n=len(b.names);Gm=[None]*n;H=[A(h) for h in b.head]
    for i,nm in enumerate(b.names):
        P=Gm[b.parent[i]] if b.parent[i]>=0 else np.eye(4);L=np.eye(4)
        for ax_,d in ro.get(nm,[]):
            a=math.radians(d);k=nz(A(ax_,float));K=A([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);m3=np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K;M4=np.eye(4);M4[:3,:3]=m3;M4[:3,3]=H[i]-m3@H[i];L=M4@L
        Gm[i]=P@L
    return lambda nm,p:(Gm[b.idx[nm]]@np.r_[p,1])[:3]
f0=fk(rots);sol0=min(f0('foot.L',b.head[b.idx['foot.L']])[1],f0('foot.R',b.head[b.idx['foot.R']])[1],f0('lowerleg01.R',b.head[b.idx['lowerleg01.R']])[1],f0('lowerleg01.L',b.head[b.idx['lowerleg01.L']])[1])-.05
bouche=f0('head',A([0,mo-.030,hc[2]+.10]));print('bouche',bouche,'sol',sol0)
def ik(e,cible,x0,coude):
    ax=[(1,0,0),(0,1,0),(0,0,1)]
    def ro(x):q=dict(rots);q['upperarm01.'+e]=[(ax[k],x[k]*57.3) for k in range(3)];q['lowerarm01.'+e]=[(ax[k],x[3+k]*57.3) for k in range(3)];q['wrist.'+e]=[(ax[k],x[6+k]*57.3) for k in range(3)];return q
    def c(x):
        f=fk(ro(x));h=b.hand[e];p=f('wrist.'+e,h['c']);d=f('wrist.'+e,h['c']+h['n'])-p;w=f('wrist.'+e,b.head[b.idx['wrist.'+e]]);k=f('lowerarm01.'+e,b.head[b.idx['lowerarm01.'+e]]);sh=f('upperarm01.'+e,b.head[b.idx['upperarm01.'+e]]);cd=np.linalg.norm(w-sh)
        return 60*((p-cible[0])**2).sum()+1.2*(1-d@nz(A(cible[1],float)))+1.5*max(0,(coude-k)@A([0,0,0]))+.9*(((k-coude)*A([1,1,1]))**2).sum()+.02*(x**2).sum()+.10*(x[6:]**2).sum()
    best=min((minimize(c,A(x0,float)+rs.normal(size=9)*.5,method='Powell',options=dict(maxiter=60)) for rs in [np.random.RandomState(k) for k in range(5)]),key=lambda o:o.fun);print(e,best.fun);return ro(best.x)
rots=ik('L',(A([.46,sol0+.045,bouche[2]+.10]),(0,-1,.1)),[-1.8,0,-.4,.3,0,0,-.7,0,0],A([.62,sol0+.55,bouche[2]-.25]))
rots=ik('R',(bouche+A([-.115,-.045,.16]),(.9,.15,-.35)),[-1.6,0,-.4,-1.4,0,0,0,0,0],A([-.55,bouche[1]-.42,bouche[2]-.05]))
Vp0=b.V.copy();poser(b,rots);G=b.G
def skin(P):
    d,q=T0.query(P,k=5);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);W=(W0[q]*w[...,None]).sum(1);return np.einsum('vi,ijk,vk->vj',W,G,np.c_[P,np.ones(len(P))])[:,:3]
sol_y=b.V[:,1].min();print('sol final',sol_y)
bas=A([0,-sol_y,0]);ad=lambda vf,m,c=1.,cr=45,o='root':b.add(A(vf[0])+bas,vf[1],m,o,c,cr)
# le squelette suit : ses os sont remontés du même décalage que la peau
b.tree=cKDTree(b.V+bas);b.head=[A(h)+bas for h in b.head]
Wp=b.W
def souple(P,W,ix):
    d,q=b.tree.query(P,k=6);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);W[:,:len(b.names)]=(Wp[q]*w[...,None]).sum(1)
def lie(P0):
    'poids pris au repos : ce qui flotte dans le ventre suit le buste'
    d,q=T0.query(P0,k=5);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);return (W0[q]*w[...,None]).sum(1)

F_=[f for f in b.F if all(~ven[i] for i in f)];u=sorted({i for f in F_ for i in f});r={o:i for i,o in enumerate(u)};n_=b.N;gr=.0045*(1-np.abs(noise(V0,26)))**3
ad(bl((b.V-n_*gr[:,None])[u],[[r[i] for i in f] for f in F_],[sub(1)]),'peau',1,50,souple)
print('mains',b.hand['L']['c']+bas,b.hand['R']['c']+bas,'tete',b.hc+bas,'bouche',mo,'haut',b.V[:,1].max()-sol_y)
# ---------------- la cage : côtes, colonne, noir au fond
tb=BVHTree.FromPolygons([tuple(v) for v in V0],b.F)
for k,y in enumerate(np.linspace(ys+.035,yr+.075,7)):
    for s in(1,-1):
        P=[]
        for a in np.linspace(14,166 if k<5 else 128,22):
            a_=math.radians(180-a);d=A([s*math.sin(a_),0,math.cos(a_)]);h=tb.ray_cast(Vector((0,y,-.01)),Vector(d));rr=(h[3] if h[0] else .12);P.append(A([0,y-.045*ss(30,150,a),-.01])+d*(rr*(1.0+.16*math.sin(math.radians(a))*(1 if k>1 else .6))+.004))
        P=gaussian_filter(A(P),(1.2,0));t=np.linspace(0,1,len(P));ad((lambda vf:(skin(vf[0]),vf[1]))(sweep(P,.0125-.004*t,.0095-.003*t,7)),'os',1,60,'cageL' if s>0 else 'cageR')
cq=[A([0,y,-.028+.01*math.sin((y-yr)*14)]) for y in np.linspace(yr-.02,ys+.08,11)]
for i,p in enumerate(cq):
    v,f=lathe([(.020,-.012),(.026,-.007),(.026,.007),(.020,.012)],9);ad((skin(v+p),f),'os',1,45,souple);v,f=slab([(-.006,-.006),(.006,-.006),(.003,.030),(-.003,.030)],.010,[]);ad((skin(place(v,p+A([0,0,-.015]),y=(0,-.3,-1))),f),'os',1,45,souple)
v,f=sdf(lambda P:S.ell(P,(0,(yr+ys)/2+.02,-.025),(.105,(ys-yr)/2+.05,.045)),(-.13,yr-.10,-.10),(.13,ys+.14,.05),.014);ad((skin(v),f),'noir',1,45,'ventre');v,f=sdf(lambda P:S.ell(P,(0,(yr+ys)/2+.01,.005),(.070,(ys-yr)/2-.01,.040))+.022*noise(P,22),(-.12,yr-.05,-.08),(.12,ys+.10,.08),.013);ad((skin(v),f),'feu',1,45,'ventre')
# ---------------- ceux qu'il a mangés
def petit(P_,e,dc=.10):
    q=homme(.35,.1);poser(q,P_);v,f=q.region(np.ones(len(q.V),bool),0.,[dec(dc)]);v=v-q.J['spine03'];v2=v*e;q2=dict(h=(q.hc-q.J['spine03'])*e,a={k:(q.hand[k]['c']-q.J['spine03'])*e for k in'LR'});return v2,f,q2
PS=[{'upperarm01.L':[((0,0,1),95)],'upperarm01.R':[((0,0,1),-70)],'head':[((1,0,0),-24)],'upperleg01.L':[((1,0,0),-40)],'lowerleg01.L':[((1,0,0),50)]},{'spine03':[((1,0,0),35)],'upperarm01.L':[((1,0,0),-90)],'upperarm01.R':[((1,0,0),-110)],'upperleg01.L':[((1,0,0),-80)],'upperleg01.R':[((1,0,0),-95)],'lowerleg01.L':[((1,0,0),90)],'lowerleg01.R':[((1,0,0),100)]},{'upperarm01.L':[((0,0,1),60),((1,0,0),-60)],'upperarm01.R':[((0,0,1),-95)],'spine03':[((0,0,1),24)],'head':[((0,0,1),30)]}]
E=.150;Pt=[petit(p,E) for p in PS]
for i in range(15):
    v,f,q=Pt[i%3];o=A([R.uniform(-1,1)*.070,R.uniform(yr+.03,ys-.01),R.uniform(.020,.095)]);z=R.normal(size=3);y=R.normal(size=3)+A([0,.8,0]);v=place(v,o,y=y,z=z);ad((skin(v),f),'victime',1,50,'ventre')
for i in range(9):  # des bras qui passent entre les côtes
    y=R.uniform(yr+.04,ys-.02);a=R.uniform(-1.2,1.2);d=A([math.sin(a),R.uniform(-.7,.1),math.cos(a)]);h=tb.ray_cast(Vector((0,y,-.01)),Vector((math.sin(a),0,math.cos(a))));p=A([0,y,-.01])+A([math.sin(a),0,math.cos(a)])*((h[3] if h[0] else .1)*.8)
    C=[p-d*.03,p+d*.035,p+d*.075+A([0,-.012,0])];v,f=sweep(crv(C,8),np.linspace(.0075,.0050,8),None,7);ad((skin(v),f),'victime',1,45,'ventre')
    for k in np.linspace(-1,1,4):w_=nz(d+np.cross(nz(d),A([0,1,0]))*k*.5+A([0,-.3,0]));v,f=sweep([C[2],C[2]+w_*.010,C[2]+w_*.018],[.0024,.002,.0008],None,5);ad((skin(v),f),'victime',1,45,'ventre')
# ---------------- celui qu'il porte à sa bouche
rh=b.RH;gu=b.hc+rh@(A([0,mo-.020,hc[2]+.075])-hc);hm=b.hand['R']['c'];dv=nz(gu-hm)*.6+A([.35,.45,-.3]);dv=nz(dv);v,f,q=petit({'upperarm01.L':[((0,0,1),110)],'upperarm01.R':[((0,0,1),-40)],'spine03':[((1,0,0),-16)],'upperleg01.L':[((1,0,0),-34)],'lowerleg01.L':[((1,0,0),46)],'upperleg01.R':[((1,0,0),14)]},.20,.2)
v=place(v,gu-dv*.085+A([0,.0,.02]),y=dv,z=(0,-.2,1) if abs(dv[1])<.9 else (0,0,1));ad((v,f),'victime',1,50,'proie');PRO=v.mean(0)
for i in range(12):o=gu+R.normal(size=3)*A([.05,.03,.03])+A([0,-.10*R.rand()*2.2,.03]);v,f=ball(R.uniform(.004,.013),6,4,(1,.8,.9));ad((v+o,f),'victime',1,20,'proie')
# gorge, dents, yeux
v,f=ball(.032,14,9,(1.05,1.15,.8));ad((v@rh.T+(b.hc+rh@(A([0,mo-.018,hc[2]+.030])-hc)),f),'noir',1,45,'head')
for i,x in enumerate(np.linspace(-.022,.022,7)):
    for (yy,sg,zz) in((mo+.004,-1,.078),(mo-.052,1,.058)):
        if R.rand()<.25:continue
        v,f=lathe([(.0036,0),(.0034,.006),(.0022,.010+.004*R.rand()),(.0008,.013)],6);p=A([x,yy,hc[2]+zz-9*x*x]);ad((place(v,b.hc+rh@(p-hc),y=rh@A([0,sg,.1])),f),'os',1,40,'head')
for s in(1,-1):
    p=A([s*abs(hz[0]),hz[1]+.001,hz[2]-.006]);v,f=ball(.0150,12,8);ad((v@rh.T+(b.hc+rh@(p-hc)),f),'noir',1,45,'head');v,f=ball(.0090,9,6);ad((v@rh.T+(b.hc+rh@(p+A([0,0,.0100])-hc)),f),'feu',1,45,'head')
# ---------------- cheveux et barbe : longues mèches qui traînent
H=b.lk['head']>.9;ids=np.where(H)[0];cr=[i for i in ids if V0[i,2]<hc[2]+.030-.10*max(0,hc[1]+.06-V0[i,1])*8 and V0[i,1]>hc[1]-.06];ba=[i for i in ids if V0[i,1]<mo-.030 and V0[i,2]>hc[2]+.010 and abs(V0[i,0])<.055]
def meche(p,n,L,r,dep,tire,m):
    g=A([0,-1,0]);C=[p-n*.010,p+n*.016];d=nz(n*.8+dep)
    for k in range(9):
        d=nz(d*.62+g*(.30+.08*k)*tire+dep*.25+R.normal(size=3)*.07);q=C[-1]+d*L/9;q[1]=max(q[1],sol_y+.010+.01*R.rand())
        h=b.bvh.find_nearest(Vector(q))
        if h[0] is not None:
            e_=q-A(h[0]);l=np.linalg.norm(e_)
            if l<.030 or e_@A(h[1])<0:q=A(h[0])+A(h[1])*.030
        C.append(q)
    C=crv(C,20);t=np.linspace(0,1,20);w=r*(.55+.9*np.sin(np.minimum(1,t*1.1)*2.6))*(1-t**3*.96);v,f=sweep(C,w,w*.42,7,up=n);o0=A(C[0])+bas
    def wm(P,W,ix):k=ss(.10,.42,np.linalg.norm(P-o0,axis=1));W[:,ix['head']]=1-k;W[:,ix['crin']]=k
    ad((v,f),m,.85+.15*R.rand(),60,wm)
for i in R.choice(cr,96,replace=False):
    n=b.N[i];meche(b.V[i],n,R.uniform(.42,.86),R.uniform(.013,.021),A([.48*np.sign(V0[i,0])*(abs(V0[i,0])>.02),.16,-.85]),.52,'poil' if R.rand()<.65 else 'poil2')
for i in R.choice(ba,min(26,len(ba)),replace=False):meche(b.V[i],b.N[i],R.uniform(.20,.40),R.uniform(.010,.016),A([0,-.35,.18]),.9,'poil' if R.rand()<.7 else 'poil2')
# couronne brisée
c=hc+A([0,.070,-.010])
P=[]
for a in np.linspace(.5,5.3,40):
    d=A([math.sin(a),0,math.cos(a)]);h=tb.ray_cast(Vector(c+d*.3),Vector(-d));P.append((A(h[0]) if h[0] else c+d*.08)+d*.016)
P=gaussian_filter(A(P),(1.2,0));fx=lambda v:(np.asarray(v)-hc)@rh.T+b.hc
v,f=sweep(P,.017,.009,8,up=(0,1,0));ad((fx(v),f),'or',1,45,'head')
for i in range(1,39,4):
    d=nz(P[i]-c);v,f=slab([(-.014,0),(.014,0),(.010,.100),(0,.150+.07*(i%8==1)),(-.010,.090)],.010,[bev(.0015,1)]);ad((fx(place(v,P[i],y=(d[0]*.45,1,d[2]*.45),z=d)),f),'or',1,45,'head')
# ---------------- pagne
yb=J0['root'][1]+.03;at_=[]
for q_,(a0,a1) in enumerate(((-150,150),)):
    nu,nv=70,16;Vd=[]
    for i in range(nu+1):
        a=math.radians(a0+(a1-a0)*i/nu);d=A([math.sin(a),0,math.cos(a)]);h=tb.ray_cast(Vector((0,yb,0)),Vector(d));r0=(h[3] if h[0] else .12)+.010
        for j in range(nv+1):q=j/nv;Vd.append(A([0,yb-.30*q*(1+.2*math.sin(i*.9)),0])+d*(r0+.03*q+.010*math.sin(i*1.3)*q))
    ad(bl(skin(A(Vd)),[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)],[sol(.006)]),'toile',1,70,souple)
# ---------------- la faux, plantée sous sa main
hl=b.hand['L']['c'];g=sol_y;C=crv([hl+A([-.02,.02,-.34]),hl+A([0,.012,-.05]),hl+A([.01,.010,.24])],20);v,f=sweep(C,.014,None,9);ad((v,f),'bois',1,45,'faux')
for z in(2,6,14):v,f=lathe([(.017,-.012),(.018,.012)],10);ad((place(v,C[z],y=C[z+1]-C[z]),f),'or',1,45,'faux')
B0=C[-1];c0=[B0,B0+A([.05,.02,.12]),B0+A([.22,.05,.26]),B0+A([.46,.07,.24]),B0+A([.62,.03,.06]),B0+A([.64,.0,-.10])];K=crv(c0,30);Vf=[];t=np.linspace(0,1,30);nx=np.gradient(K,axis=0)
for i in range(30):
    T_=nz(nx[i]);n2=nz(np.cross(T_,A([0,1,0])));w_=.085*(1-t[i]**2.2)+.004
    for (a,h_) in((-.35,.010),(-.30,-.010),(.65,-.001),(.65,.001)):Vf.append(K[i]-n2*w_*a*-1*(-1)+A([0,h_*(1-t[i]*.6),0]))
Ff=[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(29) for k in range(4)]+[(3,2,1,0),(116,117,118,119)];ad((A(Vf),Ff),'fer',1,30,'faux')
# le métal en fusion sous la peau : des fentes d'or qui courent du ventre vers les mains
tv=BVHTree.FromPolygons([tuple(q) for q in b.V],b.F)
def fente(p,d,n,r0,k=0):
    h=tv.find_nearest(Vector(p));P=[A(h[0])];N=[A(h[1])];d=nz(A(d,float))
    for i in range(n):
        q=P[-1]+nz(d+R.normal(size=3)*.8*(1 if i%2 else .35))*R.uniform(.022,.045);h=tv.find_nearest(Vector(q))
        if h[0] is None or not h[3]<.05:break
        if b.lk['head'][T_v(A(h[0]))]>.4:break
        P.append(A(h[0]));N.append(A(h[1]))
        if k<2 and R.rand()<.26:fente(P[-1],np.cross(N[-1],d)*(1 if R.rand()<.5 else -1)+d*.5,n//2,r0*.6,k+1)
    if len(P)>3:t=np.linspace(1,.15,len(P))*r0;v,f=sweep(A(P)+A(N)*.0012,t,t*.45,5,up=A(N));ad((v,f),'feu',1,60,souple)
_tk=cKDTree(b.V);T_v=lambda p:_tk.query(p)[1]
for e in'LR':
    a,c,w=b.J['upperarm01.'+e],b.J['lowerarm01.'+e],b.J['wrist.'+e]
    for k in range(5):fente(a+R.normal(size=3)*.05,c-a,13,.0052)
    for k in range(5):fente(c+R.normal(size=3)*.05,w-c,13,.0050)
    for k in range(3):fente(b.J['upperleg01.'+e]+R.normal(size=3)*.06,b.J['foot.'+e]-b.J['upperleg01.'+e],15,.0050)
for k in range(9):fente(b.J['spine03']+R.normal(size=3)*.09,R.normal(size=3),12,.0055)
# ---------------- l'anneau : ses victimes et les ruines de son temps lui tournent autour
CA=b.J['spine01']+bas+A([0,-.10,.0])
def dalle(w,h,l):return gbox(w,h,l,3,1,.006) if 0 else box(w,h,l,.006)
for q,(rr,n,la) in enumerate(((1.02,26,.085),(1.26,34,.12),(1.52,30,.07))):
    o='ann%d'%q
    for i in range(n):
        a=i/n*2*math.pi+R.normal()*.02;d=A([math.sin(a),0,math.cos(a)]);t=A([math.cos(a),0,-math.sin(a)])
        if R.rand()<.16:continue
        L=2*math.pi*rr/n*R.uniform(.55,.95);v,f=box(la*R.uniform(.7,1.2),.030*R.uniform(.8,1.6),L,.004);v=v+R.normal(size=v.shape)*.0025;v=place(v,CA+d*rr+A([0,R.normal()*.012,0]),y=nz(A([R.normal()*.12,1,R.normal()*.12])),z=t);b.add(v,f,'ruine' if i%3 else 'os',o,.9,25)
        if q==1 and i%3==0:
            v,f=slab([(-.012,0),(.012,0),(.016,.10),(-.016,.10)],.012,[]);b.add(place(v,CA+d*(rr-.055)+A([0,.030,0]),y=d,z=(0,1,0)),f,'or',o,1,40)
    if q!=1:
        for i in range(11 if q==0 else 15):
            a=(i+.5*R.rand())/(11 if q==0 else 15)*2*math.pi;d=A([math.sin(a),0,math.cos(a)]);v,f,_=Pt[i%3];e=R.uniform(1.0,1.5);v=place(v*e,CA+d*(rr+R.normal()*.03)+A([0,.05+R.normal()*.03,0]),y=R.normal(size=3)+A([0,.6,0]),z=R.normal(size=3));b.add(v,f,'victime',o,1,50)

M_=dict(peau=dict(c='#38343a',r=.95,k='tissu',ds=True),os=dict(c='#cfc6ab',r=.95,k='tissu'),victime=dict(c='#e3d9c3',r=.95,k='tissu'),noir=dict(c='#0a090b',r=1,ao=0),ruine=dict(c='#6d675e',r=.95,k='tissu'),poil=dict(c='#d9d6cb',r=1,k='tissu'),poil2=dict(c='#a7a49a',r=1,k='tissu'),toile=dict(c='#3f2325',r=.95,k='tissu',ds=True),bois=dict(c='#4d3524',r=.9,k='tissu'),fer=dict(c='#9aa3a8',r=.4,k='metal',ds=True),feu=dict(c='#ff7a1e',ao=0));M_['or']=dict(c='#c8932c',r=.4,k='metal',m=.6)
jn=lambda n:b.J[n]+bas
b.export('/home/claude/perso/out/saturne.glb',M_,[('ventre','spine05',jn('spine03')),('cageL','spine05',jn('spine03')),('cageR','spine05',jn('spine03')),('crin','spine01',jn('head')),('faux','wrist.L',b.hand['L']['c']+bas),('proie','wrist.R',b.hand['R']['c']+bas)]+[('ann%d'%q,'root',CA) for q in range(3)],dict(axe=(b.G[b.idx['spine03']][:3,:3]@A([0,1,0])).tolist(),lame=[(K[4]+bas).tolist(),(K[-1]+bas).tolist()]))
