# La petite soeur de Brother : caban marine trop grand, écharpe rouge, masque à gaz à grande visière. Le visage ne se voit jamais.
from kit import *
from corps import *
b=fillette();J=b.J;hc=b.hc;K=1.06
H=lambda P:np.asarray(P)*K+hc+A([0,.004,.002])
def head(VF,mat,c=1.,cr=38):b.add(H(VF[0]),VF[1],mat,'head',c,cr)
both=((1,'L'),(-1,'R'));l=b.lk;R1=np.random.RandomState(5);fw=(0,0,1);yn=J['neck01'][1];yb=J['root'][1]+.055;yS=J['spine01'][1];ZC=.0
# ---- collants épais, gants de laine
V,F=b.region((b.V[:,1]<yb-.01)&(l['wrist']+l['finger']+l['lowerarm01']<.1),.006,[sub(1)],plis(b,.35));V,F=bl(V,F,[dec(.5)]);b.add(V,F,'bas')
V,F=b.region((l['finger']+l['wrist'])>.35,.0045,[sub(1)]);V,F=bl(V,F,[dec(.6)]);b.add(V,F,'laine')
# ---- caban : buste droit, un peu trop large
def coffre(a,y):
    t=math.radians(a);k=1+.10*float(ss(yS,yb-.03,y));s_,c=math.sin(t),math.cos(t);RX,RZ=.128*k*(1-.12*float(ss(yS+.03,yn,y))),.106*k*(1-.12*float(ss(yS+.02,yn,y)));r=(abs(s_/RX)**2.5+abs(c/RZ)**2.5)**(-1/2.5);return A([s_*r,y,ZC+c*r])
def nr(a,y):n=nz(np.cross(coffre(a+2,y)-coffre(a-2,y),coffre(a,y+.004)-coffre(a,y-.004)));return n if n@(coffre(a,y)-A([0,y,ZC]))>0 else -n
wB=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(yS-.10,yS+.02,P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(yS-.10,yS+.02,P[:,1])))
an=np.linspace(0,360,73);ys=np.r_[np.linspace(yb-.03,yn-.075,14),yn-.045,yn-.020];V=[];F=[]
for a in an:
    for j,y in enumerate(ys):
        p=coffre(a,y);q=max(0,(y-(yn-.075))/.055);p=A([p[0]*(1-.50*q),p[1],p[2]*(1-.32*q)]);pl=.0022*math.sin(a*.19+y*46)+.0016*math.sin(a*.41-y*70);V.append(p+nr(a,y)*pl)
m_=len(ys);F=[(i*m_+j,(i+1)*m_+j,(i+1)*m_+j+1,i*m_+j+1) for i in range(72) for j in range(m_-1)];V,F=weld(V,F);b.add(V,F,'caban',wB,1,70)
# manches, revers retournés
def am(V):
    t=np.zeros(len(V))
    for e in'LR':a,w=J['lowerarm01.'+e],J['wrist.'+e];q=((V-a)@(w-a))/((w-a)@(w-a));t=np.where(V[:,0]*(1 if e=='L' else -1)>.09,q,t)
    return t
V,F=b.region((l['upperarm01']+l['lowerarm01']+l['clavicle']+l['wrist']>.30)&(np.abs(b.V[:,0])>.075)&(l['finger']<.2)&(am(b.V)<.98),lambda V:.0125+.0110*np.clip(am(V)+.2,0,1.1),[sub(1)],plis(b,1.2));V,F=bl(V,F,[sol(.004),dec(.55)]);b.add(V,F,'caban')
for s,e in both:
    a0,a1,w1=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e];f_=nz(w1-a1);ob=nz(A([s,.2,.2])-f_*(A([s,.2,.2])@f_))
    V,F=b.shell(a1,w1,ob,(-180,180),(lambda u:.70+.02*math.cos(u*math.pi),lambda u:1.0),off=lambda u,v:.0275+.0040*v,n=(28,5),wrap=True,smooth=1.6,mods=[sol(.006),bev(.0025,2)]);b.add(V,F,'caban_c','lowerarm01.'+e);g=b.grid
    V,F=sweep(np.r_[g[:-1,0],g[:1,0]]+nz(np.r_[g[:-1,0],g[:1,0]]-g[:-1,0].mean(0))*.0065,.0024,n=6);b.add(V,F,'rouge','lowerarm01.'+e,1,70)
    p=g[14,2];n=nz(g[14,2]-g[:-1,2].mean(0));v,f=lathe([(.0085,0),(.0090,.0015),(.0070,.0032),(.0030,.0026)],14);b.add(place(v,p+n*.0072,y=n),f,'or','lowerarm01.'+e)
    h=b.hand[e];V,F=b.shell(w1-f_*.010,h['c'],ob,(-180,180),(.0,.26),off=.0085,n=(24,1),wrap=True,mods=[sol(.003),bev(.001,1)]);b.add(V,F,'laine_c','wrist.'+e)
# ---- jupe du caban, robe claire dessous
at=lambda a:(coffre(a,yb-.02),nr(a,yb-.02)*A([1,0,1]));wj=jupe(b,yb,1.,.17,.070,cz=ZC)
def plR(k,a_):return lambda i,q:a_*q**.8*(math.sin(i*2*math.pi*k)*.8+.35*math.sin(i*2*math.pi*k*2+1.2+q))
drape(b,at,yb-.045,0,360,lambda u:yb-.045-.345,lambda q,a:-.010+.070*q,plR(20,.0100),'robe',wj,160,10,t=.0025)
yl=yb-.045-.345;V,F=strap([coffre(a,yb-.02)*A([1,0,1])+nr(a,yb-.02)*A([1,0,1])*(-.010+.070*.965+plR(20,.0100)(a/360,.965))+A([0,yl+.016,0]) for a in np.linspace(0,360,161)],.010,.0022,A([nr(a,yb-.02)*A([1,0,1]) for a in np.linspace(0,360,161)]));b.add(V,F,'robe_o',wj,1,70)
Lc=.245;evc=lambda q,a:.004+.090*q**.95;pc=lambda i,q:q**.9*(.011*math.sin(i*2*math.pi*7+.6)+.004*math.sin(i*2*math.pi*13+q*2))
for a0,a1 in((7,173),(177,367)):
    drape(b,at,yb-.022,a0,a1,lambda u:Lc,evc,lambda i,q,a0=a0,a1=a1:pc((a0+(a1-a0)*i)/360,q),'caban',wj,60,12,t=.0050)
    pt=lambda a,q,e=.0:coffre(a,yb-.02)*A([1,0,1])+nr(a,yb-.02)*A([1,0,1])*(evc(q,a)+pc(a/360,q)+e)+A([0,yb-.022-q*Lc,0])
    A_=np.linspace(a0+.5,a1-.5,61);N_=A([nr(a,yb-.02)*A([1,0,1]) for a in A_]);V,F=strap([pt(a,.925,.0015) for a in A_],.036,.0055,N_);b.add(V,F,'caban_c',wj,1,70);V,F=sweep([pt(a,.845,.0045) for a in A_],.0022,n=6);b.add(V,F,'rouge',wj,1,70)
    for a in(a0+.4,a1-.4):V,F=sweep([pt(a,q,.0015) for q in np.linspace(.02,1.,10)],.0030,n=6);b.add(V,F,'caban_c',wj,1,70)
# ceinture tenue dans le dos, deux boutons
Q=[coffre(a,yb+.006)+nr(a,yb)*.0045 for a in np.linspace(0,360,73)];V,F=strap(Q,.026,.0050,A([nr(a,yb) for a in np.linspace(0,360,73)]));b.add(V,F,'caban_c','spine05',1,60)
def bouton(p,n,r,bone):
    v,f=lathe([(r,0),(r*1.05,.0018),(r*.82,.0042),(r*.45,.0034),(r*.15,.0046)],16);b.add(place(v,p,y=n),f,'or',bone,1,32)
for a in(168,192):bouton(coffre(a,yb+.006)+nr(a,yb)*.0095,nr(a,yb),.0088,'spine05')
# croisure et double rangée de boutons
Q=[coffre(14-4*t,yb-.02+t*(yn-.085-yb+.02))+nr(12,yS)*.0020 for t in np.linspace(0,1,12)];V,F=strap(Q,.012,.0042,A([nr(12,yS)]*12));b.add(V,F,'caban_c',wB,1,70)
for y in np.linspace(yb+.045,yn-.125,3):
    for a in(-20,24):bouton(coffre(a,y)+nr(a,y)*.0032,nr(a,y),.0098,wB)
for s in(1,-1): # poches à rabat
    p,n=pt(s*46,.30,.004),nr(s*46,yb-.02);M=lambda P:place(np.asarray(P),p,z=nz(n+A([0,.28,0])),y=(0,1,0));v,f=slab([(-.034,.012),(.034,.012),(.032,-.018),(0,-.024),(-.032,-.018)],.007,[bev(.002,2)]);b.add(M(v),f,'caban_c',wj);bouton(M([(0,-.010,.0040)])[0],nz(n+A([0,.28,0])),.0062,wj)
# ---- pèlerine courte sur les épaules, bordée de rouge et de blanc
bvC=BVHTree.FromPolygons([tuple(v) for V,F,*_ in b.parts[2:4] for v in V],[tuple(int(i)+o for i in f) for o,(V,F,*_) in zip((0,len(b.parts[2][0])),b.parts[2:4]) for f in F])
nP,mP=72,9;G=np.zeros((nP+1,mP+1,3))
for i in range(nP+1):
    a=2*math.pi*i/nP;s_,c=math.sin(a),math.cos(a)
    for j in range(mP+1):
        t=j/mP;r=.050+t*(.112+.062*abs(s_)**1.6);x,z=s_*r,ZC+c*(r*.98-.004);h=bvC.ray_cast(Vector((x,1.5,z)),Vector((0,-1,0)))[0];y=h[1] if h else -1;G[i,j]=(x,y,z)
Y=G[:,:,1]
for j in range(mP+1):
    base=yn-.012-.030*(j/mP)-.165*(j/mP)**2.0*(.62+.38*np.abs(np.cos(np.linspace(0,2*np.pi,nP+1)))**1.5);Y[:,j]=np.where(Y[:,j]<0,base,np.maximum(np.minimum(Y[:,j],yn),base))
Y=gaussian_filter(Y,(2.2,.9),mode=('wrap','nearest'));Y+=.010+.0035*np.sin(np.linspace(0,2*np.pi,nP+1)*9)[:,None]*np.linspace(0,1,mP+1)[None,:]**1.5;G[:,:,1]=Y;G[-1]=G[0]
wP=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),1-.55*ss(.085,.165,np.abs(P[:,0]))),W.__setitem__((slice(None),ix['clavicle.L']),.40*ss(.085,.165,P[:,0])),W.__setitem__((slice(None),ix['clavicle.R']),.40*ss(.085,.165,-P[:,0])),W.__setitem__((slice(None),ix['upperarm01.L']),.15*ss(.10,.17,P[:,0])),W.__setitem__((slice(None),ix['upperarm01.R']),.15*ss(.10,.17,-P[:,0])))
V,F=weld(G.reshape(-1,3),[(i*(mP+1)+j,(i+1)*(mP+1)+j,(i+1)*(mP+1)+j+1,i*(mP+1)+j+1)[::-1] for i in range(nP) for j in range(mP)]);N_=normals(V,F)
V,F=bl(V,F if N_[:,1].mean()>0 else [q[::-1] for q in F],[sol(.0045,1)]);b.add(V,F,'caban_c',wP,1,70)
E_=G[:,-1];V,F=sweep(E_+A([0,.002,0]),.0038,n=7);b.add(V,F,'rouge',wP,1,70);E2=G[:,-2]*.62+G[:,-1]*.38;V,F=sweep(E2+A([0,.0055,0]),.0050,.0014,6,up=(0,1,0));b.add(V,F,'galon',wP,1,70)
# ---- écharpe rouge : grosse maille, trop longue pour elle
def maille(q,r,mat,poids,ap=1.,rib=70,up=(0,1,0),fr=0):
    q=crv(q,max(24,int(rib)));n=len(q);t=np.arange(n);R=r*(1+.075*np.cos(t*math.pi));V,F=sweep(q,R,R*ap,14,up=up);k=V;b.add(V,F,mat,poids,1,45)
wE=lambda P,W,ix:(W.__setitem__((slice(None),ix['neck01']),.45*ss(yn+.0,yn+.06,P[:,1])),W.__setitem__((slice(None),ix['spine01']),1-.45*ss(yn+.0,yn+.06,P[:,1])))
def boucle(y,rx,rz,r,inc,ph,ap=.9):
    q=[A([math.sin(a)*rx,y+inc*math.cos(a+ph)+.006*math.sin(3*a+ph),.012+math.cos(a)*rz]) for a in np.linspace(0,2*math.pi,97)];t=np.arange(97);R=r*(1+.07*np.cos(t*math.pi)+.10*np.sin(np.linspace(0,2*math.pi,97)*2+ph));R[-1]=R[0];V,F=sweep(q,R,R*ap,14,up=(0,1,0));b.add(V,F,'echarpe',wE,1,40)
boucle(yn+.004,.080,.078,.030,-.012,.0);boucle(yn+.044,.069,.069,.0265,-.012,.5);boucle(yn+.020,.074,.080,.0245,-.030,2.4,.8)
def pan(q,w,ep,poids,n=46):
    q=crv(q,n);t=np.arange(n);W=np.full(n,w)*(1+.045*np.cos(t*math.pi))*(.72+.28*ss(0,8,t));tg=nz(np.gradient(A(q),axis=0));sh=A([[-1,-.55],[-.66,.75],[-.33,.45],[0,.8],[.33,.45],[.66,.75],[1,-.55],[.66,-.9],[.33,-.6],[0,-.9],[-.33,-.6],[-.66,-.9]]);up=pan.up;V,F=sweep(q,W,ep,shape=sh,up=up,roll=np.sin(np.linspace(0,1,n)*3)*pan.tw);b.add(V,F,'echarpe',poids,1,50)
    x=nz(np.cross(tg[-1],A(up)));e=q[-1]
    for k in np.linspace(-.88,.88,9):v,f=sweep(crv([e+x*k*w,e+x*k*w*1.05+tg[-1]*.018,e+x*k*w*1.12+tg[-1]*.040+A([0,0,.003*math.sin(k*9)])],5),[.0046,.0040,.0040,.0046,.0016],n=5);b.add(v,f,'echarpe',poids,1,60)
    for d_ in(4,8):i=n-1-d_;v,f=sweep([q[i]-x*w*1.03,q[i]+A(up)*ep*1.0,q[i]+x*w*1.03],.0045,.0020,6,up=up);b.add(v,f,'galon',poids,1,70)
yk=yn-.035;v,f=ball(.034,16,11,(1.05,.95,.72));b.add(v+A([.030,yk+.012,.104]),f,'echarpe',wE,1,60)
sf=lambda x,y:A([x,y,coffre(math.degrees(math.atan2(x,.11)),max(y,yb))[2]+.020])
pan.up=(0,0,1);pan.tw=.10;wF=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(yS-.12,yS-.0,P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(yS-.12,yS-.0,P[:,1])))
pan([A([.030,yk,.108]),sf(.040,yk-.050)+A([0,0,.012]),sf(.047,yk-.13),sf(.050,yk-.215),sf(.056,yb-.02)+A([0,0,.016])],.033,.0078,wF)
# la longue queue, dans le dos : elle vit avec le vent
D0=A([-.050,yn+.004,-.070]);T1,T2=D0+A([-.012,-.05,-.055]),D0+A([-.030,-.32,-.110])
wQ=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),1-ss(-.02,.05,D0[1]-P[:,1])),W.__setitem__((slice(None),ix['cape1']),ss(-.02,.05,D0[1]-P[:,1])*(1-ss(.20,.40,D0[1]-P[:,1]))),W.__setitem__((slice(None),ix['cape2']),ss(.20,.40,D0[1]-P[:,1])))
pan.up=(0,0,-1);pan.tw=.35;pan([D0+A([.01,.015,.020]),D0+A([0,-.010,-.020]),T1+A([0,-.03,-.005]),D0+A([-.030,-.20,-.085]),T2,D0+A([-.018,-.46,-.135]),D0+A([-.034,-.60,-.150])],.038,.0080,wQ,70)
# ---- chaussettes roulées, bottines lacées
for s,e in both:
    k,a=J['lowerleg01.'+e],J['foot.'+e];fv=b.V[b.W[:,b.idx['foot.'+e]]>.4];cx=(fv[:,0].min()+fv[:,0].max())/2;z0,z1=fv[:,2].min(),fv[:,2].max()
    bottine(b,e,a+A([0,.012,0]),k,None,cx,z0-.006,z1+.012,'cuir_b','gomme',haut=.30,l=.86,bout=0.,oct=.0060)
    for t,o_ in((.60,.0215),(.545,.0235)):V,F=b.shell(k,a,fw,(-180,180),(t,t+.075),off=lambda u,v,o_=o_:o_+.0065*np.sin(np.clip(v,0,1)*math.pi)+.0016*np.cos(u*math.pi*17),n=(68,5),wrap=True,smooth=.6,mods=[sol(.006)]);b.add(V,F,'laine_c','lowerleg01.'+e)
    ax=nz(a-k) # lacets
    fz=lambda y:(lambda r:r[0][2] if r[0] else a[2]+.05)(BT[e].ray_cast(Vector((a[0]*.9+cx*.1,y,a[2]+.4)),Vector((0,0,-1))))
    P=b.parts[-5] if False else None
    B_=[q for q in b.parts if q[2]=='cuir_b'][-1];bt=BVHTree.FromPolygons([tuple(v) for v in B_[0]],B_[1])
    def fz(x,y):r=bt.ray_cast(Vector((x,y,a[2]+.4)),Vector((0,-.0,-1)));return A(r[0])+A(r[1])*.0008 if r[0] else None
    for i in range(5):
        y=a[1]+.030+i*.0150;p0,p1=fz(a[0]-.014,y),fz(a[0]+.014,y+.010);q0,q1=fz(a[0]+.014,y),fz(a[0]-.014,y+.010);c0=fz(a[0],y+.005)
        for u_,v_ in((p0,p1),(q0,q1)):
            if u_ is not None and v_ is not None and c0 is not None:v,f=sweep([u_,c0+A([0,0,.0012]),v_],.0021,n=5);b.add(v,f,'laine_c',(lambda P,W,ix,e=e,a=a:(W.__setitem__((slice(None),ix['foot.'+e]),1-ss(a[1]+.002,a[1]+.062,P[:,1])),W.__setitem__((slice(None),ix['lowerleg01.'+e]),ss(a[1]+.002,a[1]+.062,P[:,1])))),1,70)
# ---- tête : cagoule sombre et masque à grande visière ronde
head(sdf(lambda P:np.minimum(S.ell(P,(0,.010,-.012),(.080,.098,.096)),S.cap(P,(0,-.04,-.012),(0,-.12,-.020),.050,.048)),(-.1,-.18,-.13),(.1,.13,.1),.010,.8),'cagoule')
def masque(P):
    x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);d=S.ell(x,(0,-.004,.014),(.0855,.104,.090));d=smin(d,S.ell(x,(0,-.074,.050),(.040,.034,.046)),.022);d=smin(d,S.cap(x,(.034,-.060,.058),(.066,-.080,.072),.026,.020),.016);d=smin(d,S.cap(x,(0,-.076,.080),(0,-.082,.104),.0200,.0170),.010);return np.maximum(d,-.010-P[...,2])
MF=sdf(masque,(-.12,-.13,-.02),(.12,.12,.15),.0042,.45);head(MF,'caoutchouc',1,60);on=surface_(MF)
# la visière : un grand ovale bombé, cerclé
def vis(u,v,e=0.):# u,v dans le disque unité
    X=u*.0735;Y=.0165+v*(.047 if v>0 else .053);r=math.sqrt(min(1,u*u+v*v));q=(1-r**2.3);return A([X*(1+e*7),Y+v*e*.6,.0965-.030*(abs(u)**2.2)-.010*max(0,v)**2+.0155*q+e])
nr_,na_=8,56;V=[vis(0,0)]+[vis(math.sin(2*math.pi*i/na_)*k/nr_,math.cos(2*math.pi*i/na_)*k/nr_) for k in range(1,nr_+1) for i in range(na_)];F=[(0,1+(i+1)%na_,1+i) for i in range(na_)]+[(1+(k-1)*na_+i,1+(k-1)*na_+(i+1)%na_,1+k*na_+(i+1)%na_,1+k*na_+i) for k in range(1,nr_) for i in range(na_)]
nv=normals(V,F);F=F if nv[:,2].mean()>0 else [q[::-1] for q in F];head((A(V),F),'verre',1,80)
bo=[vis(math.sin(a),math.cos(a),.0012) for a in np.linspace(0,2*math.pi,73)];head(sweep(bo,.0062,.0072,10,up=(0,0,1)),'gomme',1,60);head(sweep([vis(math.sin(a)*.975,math.cos(a)*.975,.0070) for a in np.linspace(0,2*math.pi,73)],.0022,n=6),'or',1,70)
V=[];F=[];q0=[vis(math.sin(a)*1.0,math.cos(a)*1.0) for a in np.linspace(0,2*math.pi,49)] # jupe de caoutchouc derrière le cerclage
for p in q0:
    c=A([p[0]*1.05,p[1]*1.03,p[2]-.030]);V+=[p,c]
F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(48)];head(bl(V,F,[sol(.003,0)]),'caoutchouc',1,70)
for i in range(8):a=2*math.pi*(i+.5)/8;v,f=ball(.0032,8,6);head((v+vis(math.sin(a)*1.0,math.cos(a)*1.0,.0078),f),'acier')
# reflets peints sur le verre : le ciel, une fenêtre, un fil au bord
def reflet(P,mat='reflet'):
    P=A(P);c=P.mean(0);n=len(P);V=[vis(*c,.0009)];F=[]
    for k in(.5,1.):V+=[vis(*(c+(p-c)*k),.0009) for p in P]
    F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)];nn=normals(V,F);F=F if nn[:,2].mean()>0 else [q[::-1] for q in F];head((A(V),F),mat,1,80)
arc=lambda r0,r1,a0,a1,n=12:[(math.sin(math.radians(a))*r1,math.cos(math.radians(a))*r1) for a in np.linspace(a0,a1,n)]+[(math.sin(math.radians(a))*r0(t),math.cos(math.radians(a))*r0(t)) for t,a in zip(np.linspace(1,0,n),np.linspace(a1,a0,n))]
for a0,a1 in((-104,-84),(-82,-58)):
    reflet([(math.sin(math.radians(a))*r,math.cos(math.radians(a))*r) for a,r in((a0+1,.86),((a0+a1)/2,.875),(a1-1,.86),(a1-1,.62),((a0+a1)/2,.60),(a0+1,.60))])
reflet([(math.sin(math.radians(a))*r,math.cos(math.radians(a))*r) for a,r in((-54,.88),(-49,.88),(-50,.62),(-55,.61))])
for i in range(8):a0=112+i*7;reflet([(math.sin(math.radians(a))*r,math.cos(math.radians(a))*r) for a,r in((a0,.885),(a0+7.1,.885),(a0+7.1,.885-.055*math.sin((i+1)/8*math.pi)-.004),(a0,.885-.055*math.sin(i/8*math.pi)-.004))],'reflet_b')
# filtres, soupape, sangles
for s in(1,-1):
    ax=nz(A([s*.78,-.30,.56]));o2=A([s*.066,-.078,.070]);L=lambda pr,n=28:(place(lathe(pr,n)[0],o2,y=ax),lathe(pr,n)[1])
    head(L([(.0170,-.006),(.0185,.004),(.0185,.010)]),'gomme',1,32);head(L([(.0250,.008),(.0262,.010),(.0262,.030),(.0245,.0335),(.0185,.0335),(.0175,.0310)],32),'filtre',1,30);head(L([(.0178,.0300),(.0178,.0318),(.010,.0335)],24),'noir',1,30)
    for y in(.014,.020,.026):v,f=torus(.0264,.0011,32,5);head((place(v+A([0,y,0]),o2,y=ax),f),'filtre',.8,80)
    v,f=torus(.0236,.0014,30,6);head((place(v+A([0,.0338,0]),o2,y=ax),f),'rouge',1,80)
    for i in range(-2,3):v,f=box(.0300*math.sqrt(1-(i/3.1)**2),.0014,.0020,.0004);head((place(v+A([0,.0336,i*.0060]),o2,y=ax,z=(0,1,0)),f),'acier')
head((place(lathe([(.0165,0),(.0172,.003),(.0172,.010),(.0140,.013),(.0060,.0135)],24)[0],A([0,-.082,.108]),y=nz(A([0,-.35,1]))),lathe([(.0165,0),(.0172,.003),(.0172,.010),(.0140,.013),(.0060,.0135)],24)[1]),'gomme',1,30)
for i in range(3):v,f=box(.016,.0013,.0018,.0004);head((place(v+A([0,.0140,(i-1)*.0062]),A([0,-.082,.108]),y=nz(A([0,-.35,1])),z=(0,1,.35)),f),'acier')
# ---- cheveux blancs, longs, frange sur la visière
chain=[hc+A([0,.0,-.085]),hc+A([0,-.13,-.115]),hc+A([0,-.28,-.130]),hc+A([0,-.42,-.140]),hc+A([0,-.55,-.145]),hc+A([0,-.68,-.145])]
extra=os_armes(b,.024,.024)+robe_os(yb,.42,-.09)+[('cape1','spine01',D0),('cape2','cape1',D0+A([-.030,-.26,-.095]))]+[(f'chev{i+1}','head' if i==0 else f'chev{i}',chain[i]) for i in range(5)]
def wh(P,W,ix):
    y=[c[1] for c in chain[:5]]
    for i in range(5):
        hi=1. if i==0 else 1-ss(y[i]-.02,y[i-1]-.02,P[:,1]);lo=ss(y[i+1]-.02,y[i]-.02,P[:,1]) if i<4 else 1.;W[:,ix[f'chev{i+1}']]=np.maximum(hi*lo,1e-4)*(1-.97*ss(hc[1]-.075,hc[1]+.015,P[:,1]))
    W[:,ix['head']]=ss(hc[1]-.075,hc[1]+.015,P[:,1])
zb=lambda y:-.105-.055*float(ss(hc[1]-.05,yn-.04,y))*1.0-.02*float(ss(yn-.05,yb,y)) if y<hc[1]-.02 else -.100
def ruban(q,w,ep,poids,c=1.,sg=0.,up=None,mat='cheveux',bout=6):
    q=gaussian_filter(A(q),(1.3,0),mode='nearest');n=len(q);t=np.linspace(0,1,n);W=w*(.45+.55*np.minimum(1,t*4))*(1-t**bout)**.9*(1-.35*t)+.0004;sh=A([[-1,-.15],[-.5,.55],[0,.80],[.5,.55],[1,-.15],[0,-.5]]);V,F=sweep(q,W,W*ep,shape=sh,up=np.tile(A(up if up is not None else (0,0,-1.)),(n,1)),roll=sg*np.sin(t*2.6));b.add(V,F,mat,poids,c,60)
sg_=lambda x:math.copysign(abs(x)**.92,x)
calo=lambda a,v,e=0.:A([math.sin(a)*(.0885+e)*math.sin(v*math.pi/2)**.85,.020+(.100+e)*sg_(math.cos(v*math.pi/2)),math.cos(a)*(.0985+e)*math.sin(v*math.pi/2)**.85-.010])
n,m=72,12;V=[calo(i/n*2*math.pi,max(1e-3,j/m)*(1.12 if abs(math.sin(i/n*math.pi))>.45 else .93)) for i in range(n) for j in range(m+1)];F=[(i*(m+1)+j,i*(m+1)+j+1,((i+1)%n)*(m+1)+j+1,((i+1)%n)*(m+1)+j) for i in range(n) for j in range(m)];V,F=weld(V,F,2e-4);head(bl(V,F,[sol(.003,-1)]),'cheveux',.84,60)
V=[];F=[];nu,nv_=30,16
for i in range(nu+1):
    u=i/nu*2-1;a=math.pi+u*1.95;sx=math.sin(a);p0=H(calo(a,.86,-.002))
    for j in range(nv_+1):
        v=j/nv_;y=p0[1]-(.40+.04*math.cos(a-math.pi)+.03*math.sin(i*2.7))*v;x=sx*(.0905+.050*v**.9);z=p0[2]*(1-ss(0,.25,v))+(zb(y)+.012+.050*abs(sx)**2*(.5+.5*v))*ss(0,.25,v);V.append((x,y,z))
F=[(i*(nv_+1)+j,(i+1)*(nv_+1)+j,(i+1)*(nv_+1)+j+1,i*(nv_+1)+j+1) for i in range(nu) for j in range(nv_)];v,f=bl(V,F,[sol(.005)]);b.add(v,f,'cheveux',wh,.70,70)
for c_ in range(3):
    N_=(18,22,22)[c_]
    for i in range(N_):
        u=(i+.5)/N_*2-1;a=math.pi+u*(1.92,1.78,1.60)[c_]+R1.normal()*.03;LL=(.46,.54,.60)[c_]+.05*math.cos(a-math.pi)+R1.normal()*.035;sx=math.sin(a);w=(.0215,.0180,.0150)[c_]*(.8+.45*R1.rand());ph=R1.rand()*6;q=[H(calo(a,v,.002+.003*c_)) for v in(.10,.32,.56,.80)];p0=q[-1];pr=(.0,.012,.024)[c_]
        for v in np.linspace(.06,1,18):
            y=p0[1]-LL*v;x=sx*(.0935+.012*c_*.4+.060*v**.9-.030*ss(.7,1,v))+.012*math.sin(v*5+ph)*v;zt=zb(y)-pr*(.3+.7*math.sin(min(1,v*1.7)*1.57))+.050*abs(sx)**2*(.5+.5*v)-.030*ss(.4,1,v);z=p0[2]*(1-ss(0,.25,v))+zt*ss(0,.25,v)+math.cos(v*5+ph*1.7)*.007*v;q.append((x,y,z))
        ruban(q,w,.30,wh,(.76,.89,.98)[c_]+.07*R1.rand(),.5*math.sin(ph),(sx*.75,.05,-1))
for i in range(22):
    a=math.pi+R1.uniform(-1.6,1.6);sx=math.sin(a);LL=R1.uniform(.36,.70);ph=R1.rand()*6;p0=H(calo(a,.85,.008));q=[]
    for v in np.linspace(0,1,18):y=p0[1]-LL*v;q.append((sx*(.098+.085*v)+.02*math.sin(v*6+ph)*v,y,p0[2]*(1-ss(0,.25,v))+(zb(y)-.040+.05*abs(sx)**2-.03*v)*ss(0,.25,v)))
    ruban(q,R1.uniform(.0028,.0052),.5,wh,R1.uniform(.88,1.05),0,(sx*.75,0,-1))
# frange : mèches effilées qui mordent sur le cerclage
for i,(x,L_,w) in enumerate(((-.070,.062,.0125),(-.052,.052,.0145),(-.033,.060,.0140),(-.015,.050,.0135),(.003,.064,.0145),(.021,.052,.0140),(.039,.058,.0145),(.056,.050,.0135),(.072,.064,.0125),(-.043,.070,.0070),(.012,.074,.0065),(.048,.072,.0070))):
    a=x*11.5;q=[H(calo(a*.35,.20,.005)),H(calo(a*.7,.45,.009)),H(calo(a,.70,.016))];yv=.020+.100*math.cos(.72*math.pi/2)**.92;L_*=.72
    for v in np.linspace(.15,1,8):y=yv-L_*v*1.05;xx=x*(1.0+.10*v)+.008*math.sin(i*2.3)*v;zf=.1185-.030*(abs(x)/.0735)**2.2+.005*math.sin(v*math.pi);q.append(H((xx,y,zf)))
    ruban(q,w,.30,'head',.92+.10*R1.rand(),.18*math.sin(i*1.7),(x*5,.25,1),bout=3)
# mèches de côté, devant les oreilles, posées sur l'écharpe
wm=lambda P,W,ix:(W.__setitem__((slice(None),ix['head']),ss(yn-.06,yn+.05,P[:,1])+1e-4),W.__setitem__((slice(None),ix['spine01']),1-ss(yn-.06,yn+.05,P[:,1])))
for s in(1,-1):
    for i in range(10):
        k_=i/5;LL=(.27,.33,.24,.30,.22,.26,.36,.40,.38,.42)[i]-(.09 if s>0 else 0);q=[H(calo(s*(1.0+.55*k_),.35,.005)),H(calo(s*(1.12+.55*k_),.72,.008))];p0=H((s*.0925,.010,.052-.048*k_));q.append(p0)
        for v in np.linspace(.12,1,12):y=p0[1]-LL*v;q.append((s*(abs(p0[0])+.006+.026*float(ss(hc[1]-.09,yn+.03,y))*1.+.004*math.sin(i*2)-.014*v),y,p0[2]+.012*v+.034*float(ss(yn+.06,yn-.05,y))*(1-.5*min(1,k_))-.05*max(0,k_-1)*v))
        ruban(q,(.0125,.0095,.0120,.0085,.0110,.0080,.0150,.0140,.0150,.0140)[i],.34,wm,.88+.13*R1.rand(),.3*math.sin(i),(s*.8,0,.6))
# natte fine à gauche, grand noeud rouge
q=crv([H((.090,.022,.040)),H((.103,-.050,.046)),A([.122,yn+.020,.066]),A([.128,yn-.070,.092]),A([.120,yn-.150,.108]),A([.114,yn-.215,.110])],60)
for s_ in(0,1,2):
    P=[];t=np.linspace(0,1,60);tg=nz(np.gradient(A(q),axis=0));x_=nz(np.cross(tg,A([0,0,1])));y_=np.cross(x_,tg)
    for i in range(60):f=i*.62+s_*2.094;P.append(q[i]+x_[i]*math.sin(f)*.0085+y_[i]*math.sin(2*f)*.0045)
    V,F=sweep(P,.0088*(1-.25*t),.0075*(1-.25*t),8);b.add(V,F,'cheveux',wm,(.96,.90,1.02)[s_],60)
e=q[-1]
for i in range(7):u=R1.normal(size=3)*.35;ruban([e,e+A([u[0]*.012,-.018,u[2]*.012]),e+A([u[0]*.026,-.042,u[2]*.02+.004]),e+A([u[0]*.03,-.064,u[2]*.02])],.0060,.5,wm,.95+.08*R1.rand(),0,(0,0,1),bout=3)
def noeud(c,n,up,sc,bone):
    M=lambda P:place(np.asarray(P)*sc,c,z=n,y=up)
    for s in(1,-1):
        V,F=sweep(crv([(0,0,0),(s*.018,.010,.006),(s*.040,.012,.010),(s*.044,-.002,.008),(s*.030,-.010,.004),(s*.010,-.004,.0),(0,0,0)],26),.0130,.0016,6,up=(0,0,1));V,F=sweep(crv([(0,0,.0),(s*.022,.016,.010),(s*.046,.012,.008),(s*.046,-.010,.004),(s*.022,-.012,.0),(0,0,0)],26),.0026,.0125,shape=A([[-1,-1],[1,-1],[1,1],[-1,1]]),up=(0,0,1));b.add(M(V),F,'ruban',bone,1,60)
        V,F=strap(crv([(0,-.002,.002),(s*.012,-.022,.008),(s*.020,-.050,.006),(s*.030,-.078,.010)],12),.017,.0016,A([[s*.2,0,1]]*12));b.add(M(V),F,'ruban',bone,1,60)
    v,f=ball(.0085,12,8,(1,1.1,.9));b.add(M(v+A([0,0,.005])),f,'ruban',bone)
noeud(e+A([0,.004,.008]),nz(A([.5,0,1])),(0,1,0),.95,wm);noeud(H(calo(math.pi*.62,.62,.012)),nz(A([.75,.45,-.45])),nz(A([-.45,.9,0])),1.25,'head')
# ---- besace de cuir, un lycoris rouge glissé dedans
q=[];N_=[]
for t in np.linspace(0,1,22):
    a=28+t*(-100-28);y=yn-.070-t*(yn-.070-(yb-.035));p=coffre(a,y);n=nr(a,y);q.append(p+n*(.0085+.010*ss(.7,1,t)));N_.append(n)
V,F=strap(q,.016,.0032,A(N_));b.add(V,F,'cuir_s',wB,1,60);q=[];N_=[]
for t in np.linspace(0,1,22):
    a=28+t*(260-28);y=yn-.070+.0*t-t*(yn-.070-(yb-.035));p=coffre(a,y);n=nr(a,y);q.append(p+n*(.0085+.010*ss(.7,1,t)));N_.append(n)
V,F=strap(q,.016,.0032,A(N_));b.add(V,F,'cuir_s',wB,1,60)
sA=-98;sp=coffre(sA,yb-.02)+nr(sA,yb-.02)*.052+A([0,-.095,.0]);sn=nz(nr(sA,yb-.02)+A([0,.16,0]));M=lambda P:place(np.asarray(P),sp,z=sn,y=(0,1,0));wS=lambda P,W,ix:(W.__setitem__((slice(None),ix['root']),.55),W.__setitem__((slice(None),ix['upperleg01.R']),.45))
v,f=box(.120,.096,.042,.008,.94,3);b.add(M(v),f,'cuir_s',wS);v,f=slab([(-.064,.052),(.064,.052),(.062,-.014),(.040,-.028),(-.040,-.028),(-.062,-.014)],.007,[bev(.0025,2)]);b.add(M(v+A([0,0,.0235])),f,'cuir_s',wS,.90);v,f=box(.126,.010,.050,.003);b.add(M(v+A([0,.050,.001])),f,'cuir_s',wS,.8)
for x in(-.032,.032):v,f=box(.012,.050,.004,.001);b.add(M(v+A([x,-.012,.0285])),f,'cuir_b',wS);v,f=box(.017,.012,.005,.001);b.add(M(v+A([x,-.026,.0305])),f,'or',wS)
fc=A([.030,.112,.006]);fa=nz(A([.25,1,.35]))
V,F=sweep(crv([A([.018,.040,.0]),A([.020,.075,.002]),fc],8),.0024,n=6);b.add(M(V),F,'tige',wS)
for i in range(7):
    a=2*math.pi*i/7+.2;d=A([math.cos(a),0,math.sin(a)]);q=crv([(0,0,0),d*.018+A([0,.024,0]),d*.044+A([0,.027,0]),d*.058+A([0,.006,0]),d*.050+A([0,-.014,0])],14);V,F=sweep(q,.0098*np.sin(np.linspace(.25,3.0,14))**.7,.0014,6,up=(0,1,0));b.add(M(place(V,fc,y=fa)),F,'petale',wS,1,60)
    d=A([math.cos(a+.45),0,math.sin(a+.45)]);V,F=sweep(crv([(0,0,0),d*.028+A([0,.004,0]),d*.062+A([0,.020,0]),d*.074+A([0,.048,0])],9),.0014,n=4);b.add(M(place(V,fc,y=fa)),F,'petale',wS,1,60)
M_=dict(bas=dict(c='#23262f',r=.9,k='tissu'),laine=dict(c='#5b1a20',r=.95,k='tissu'),laine_c=dict(c='#d9d2c4',r=.95,k='tissu'),caban=dict(c='#22365a',r=.9,k='tissu',ds=True),caban_c=dict(c='#1a2a49',r=.9,k='tissu',ds=True),robe=dict(c='#dcd8d2',r=.85,k='soie',ds=True),robe_o=dict(c='#a61a22',r=.8,k='soie'),rouge=dict(c='#b3161f',r=.7,k='soie'),galon=dict(c='#e8e2d6',r=.8,k='soie'),
 echarpe=dict(c='#c4141e',r=.95,k='tissu',aok=.55),ruban=dict(c='#bf141f',r=.6,k='soie',ds=True),or_=0,cuir_b=dict(c='#3a241b',r=.5,k='cuir'),cuir_s=dict(c='#7a4a28',r=.6,k='cuir'),gomme=dict(c='#17181b',r=.6),caoutchouc=dict(c='#33373d',r=.55),cagoule=dict(c='#1b1d22',r=.9,k='tissu'),noir=dict(c='#0c0d10',r=.5),
 verre=dict(c='#0b121c',r=.05,k='laque',ao=0),reflet=dict(c='#a9c6d8',r=.1,ao=0),reflet_b=dict(c='#4a6a80',r=.1,ao=0),acier=dict(c='#878d95',r=.35,m=.9,k='metal'),filtre=dict(c='#566052',r=.6,k='laque'),cheveux=dict(c='#f6f6fa',r=.46,k='poil',ds=True,aok=.42),petale=dict(c='#e0101c',r=.6,ds=True),tige=dict(c='#3f6a3a',r=.7))
del M_['or_'];M_['or']=dict(c='#c79a45',r=.28,m=.95)
g=[[14,24,16],[34,44,30]];pose=dict(y=-.004,rot=dict(root=[0,-4,0],spine03=[1,2,0],spine01=[0,2,0],neck01=[2,0,2],head=[3,5,4]),aim={'clavicle_L':['upperarm01_L',[1,.04,0]],'clavicle_R':['upperarm01_R',[-1,.04,0]],'upperarm01_L':['lowerarm01_L',[.24,-1,.0]],'lowerarm01_L':['wrist_L',[.05,-1,.16]],'upperarm01_R':['lowerarm01_R',[-.24,-1,.0]],'lowerarm01_R':['wrist_R',[-.05,-1,.16]]},pieds=dict(L=dict(x=.045,z=.02,yaw=8,genou=[.04,0,1]),R=dict(x=-.045,z=-.01,yaw=-8,genou=[-.04,0,1])),main=dict(R=dict(d=[-.02,-.98,.18],up=[0,.18,.98],poing=g),L=dict(d=[.02,-.98,.18],up=[0,.18,.98],poing=g)))
if __name__=='__main__':b.export('out/soeur.glb',M_,extra,meta=dict(pose=pose,pts=dict(canon=bouche(b))))
