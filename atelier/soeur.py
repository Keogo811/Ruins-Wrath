# La petite soeur de Brother : caban marine trop grand, écharpe rouge, masque à gaz à grande visière. Le visage ne se voit jamais.
from kit import *
from corps import *
b=fillette();J=b.J;hc=b.hc+A([0,.040,0]);K=1.13
H=lambda P:np.asarray(P)*K+hc+A([0,.004,.002])
def head(VF,mat,c=1.,cr=38):b.add(H(VF[0]),VF[1],mat,'head',c,cr)
both=((1,'L'),(-1,'R'));l=b.lk;R1=np.random.RandomState(5);fw=(0,0,1);yn=J['neck01'][1];yb=J['root'][1]+.055;yS=J['spine01'][1];ZC=.0
# ---- collants épais, gants de laine
V,F=b.region((b.V[:,1]<yb-.365)&(l['wrist']+l['finger']+l['lowerarm01']<.1),.0040,[sub(1)],plis(b,.35));V,F=bl(V,F,[dec(.5)]);b.add(V,F,'bas')
V,F=b.region((l['finger']+l['wrist'])>.35,.0045,[sub(1)]);V,F=bl(V,F,[dec(.6)]);b.add(V,F,'laine')
# ---- caban : buste droit, un peu trop large
def coffre(a,y):
    t=math.radians(a);k=1+.10*float(ss(yS,yb-.03,y));s_,c=math.sin(t),math.cos(t);RX,RZ=.113*k*(1-.10*float(ss(yS+.03,yn,y))),.094*k*(1-.12*float(ss(yS+.02,yn,y)));r=(abs(s_/RX)**2.5+abs(c/RZ)**2.5)**(-1/2.5);return A([s_*r,y,ZC+c*r])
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
V,F=b.region((l['upperarm01']+l['lowerarm01']+l['clavicle']+l['wrist']>.30)&(np.abs(b.V[:,0])>.075)&(l['finger']<.2)&(am(b.V)<.98),lambda V:.0095+.0095*np.clip(am(V)+.2,0,1.1),[sub(1)],plis(b,1.2));V,F=bl(V,F,[sol(.004),dec(.55)]);b.add(V,F,'caban')
for s,e in both:
    a0,a1,w1=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e];f_=nz(w1-a1);ob=nz(A([s,.2,.2])-f_*(A([s,.2,.2])@f_))
    V,F=b.shell(a1,w1,ob,(-180,180),(lambda u:.70+.02*math.cos(u*math.pi),lambda u:1.0),off=lambda u,v:.0225+.0040*v,n=(28,5),wrap=True,smooth=1.6,mods=[sol(.006),bev(.0025,2)]);b.add(V,F,'caban_c','lowerarm01.'+e);g=b.grid
    V,F=sweep(np.r_[g[:-1,0],g[:1,0]]+nz(np.r_[g[:-1,0],g[:1,0]]-g[:-1,0].mean(0))*.0065,.0024,n=6);b.add(V,F,'rouge','lowerarm01.'+e,1,70)
    p=g[14,2];n=nz(g[14,2]-g[:-1,2].mean(0));v,f=lathe([(.0085,0),(.0090,.0015),(.0070,.0032),(.0030,.0026)],14);b.add(place(v,p+n*.0072,y=n),f,'or','lowerarm01.'+e)
    h=b.hand[e];V,F=b.shell(w1-f_*.010,h['c'],ob,(-180,180),(.0,.26),off=.0085,n=(24,1),wrap=True,mods=[sol(.003),bev(.001,1)]);b.add(V,F,'laine_c','wrist.'+e)
# ---- jupe du caban, robe claire dessous
at=lambda a:(coffre(a,yb-.02),nr(a,yb-.02)*A([1,0,1]));wj=jupe(b,yb,1.,.17,.070,cz=ZC)
def plR(k,a_):return lambda i,q:a_*q**.8*(math.sin(i*2*math.pi*k)*.8+.35*math.sin(i*2*math.pi*k*2+1.2+q))
drape(b,at,yb-.045,0,360,lambda u:yb-.045-.345,lambda q,a:-.002+.062*q,plR(20,.0100),'robe',wj,160,10,t=.0025)
yl=yb-.045-.345;V,F=strap([coffre(a,yb-.02)*A([1,0,1])+nr(a,yb-.02)*A([1,0,1])*(-.002+.062*.965+plR(20,.0100)(a/360,.965))+A([0,yl+.016,0]) for a in np.linspace(0,360,161)],.010,.0022,A([nr(a,yb-.02)*A([1,0,1]) for a in np.linspace(0,360,161)]));b.add(V,F,'robe_o',wj,1,70)
Lc=.245;evc=lambda q,a:.004+.074*q**.95;pc=lambda i,q:q**.9*(.011*math.sin(i*2*math.pi*7+.6)+.004*math.sin(i*2*math.pi*13+q*2))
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
        t=j/mP;r=.050+t*(.098+.056*abs(s_)**1.6);x,z=s_*r,ZC+c*(r*.98-.004);h=bvC.ray_cast(Vector((x,1.5,z)),Vector((0,-1,0)))[0];y=h[1] if h else -1;G[i,j]=(x,y,z)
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
boucle(yn-.012,.076,.074,.0275,-.010,.0);boucle(yn+.022,.064,.062,.0245,-.010,.5);boucle(yn+.004,.070,.076,.0225,-.022,2.4,.8)
def pan(q,w,ep,poids,n=46):
    q=crv(q,n);t=np.arange(n);W=np.full(n,w)*(1+.045*np.cos(t*math.pi))*(.72+.28*ss(0,8,t));tg=nz(np.gradient(A(q),axis=0));sh=A([[-1,-.55],[-.66,.75],[-.33,.45],[0,.8],[.33,.45],[.66,.75],[1,-.55],[.66,-.9],[.33,-.6],[0,-.9],[-.33,-.6],[-.66,-.9]]);up=pan.up;V,F=sweep(q,W,ep,shape=sh,up=up,roll=np.sin(np.linspace(0,1,n)*3)*pan.tw);b.add(V,F,'echarpe',poids,1,50)
    x=nz(np.cross(tg[-1],A(up)));e=q[-1]
    for k in np.linspace(-.88,.88,9):v,f=sweep(crv([e+x*k*w,e+x*k*w*1.05+tg[-1]*.018,e+x*k*w*1.12+tg[-1]*.040+A([0,0,.003*math.sin(k*9)])],5),[.0046,.0040,.0040,.0046,.0016],n=5);b.add(v,f,'echarpe',poids,1,60)
    for d_ in(4,8):i=n-1-d_;v,f=sweep([q[i]-x*w*1.03,q[i]+A(up)*ep*1.0,q[i]+x*w*1.03],.0045,.0020,6,up=up);b.add(v,f,'galon',poids,1,70)
yk=yn-.045;v,f=ball(.031,16,11,(1.05,.95,.72));b.add(v+A([.030,yk+.012,.098]),f,'echarpe',wE,1,60)
sf=lambda x,y:A([x,y,coffre(math.degrees(math.atan2(x,.11)),max(y,yb))[2]+.020])
pan.up=(0,0,1);pan.tw=.10;wF=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(yS-.12,yS-.0,P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(yS-.12,yS-.0,P[:,1])))
pan([A([.030,yk,.102]),sf(.040,yk-.050)+A([0,0,.012]),sf(.047,yk-.13),sf(.050,yk-.215),sf(.056,yb-.02)+A([0,0,.016])],.031,.0078,wF)
# la longue queue, dans le dos : elle vit avec le vent
D0=A([-.050,yn+.004,-.070]);T1,T2=D0+A([-.012,-.05,-.055]),D0+A([-.030,-.32,-.110])
wQ=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),1-ss(-.02,.05,D0[1]-P[:,1])),W.__setitem__((slice(None),ix['cape1']),ss(-.02,.05,D0[1]-P[:,1])*(1-ss(.20,.40,D0[1]-P[:,1]))),W.__setitem__((slice(None),ix['cape2']),ss(.20,.40,D0[1]-P[:,1])))
pan.up=(0,0,-1);pan.tw=.35;pan([D0+A([.01,.015,.020]),D0+A([0,-.010,-.020]),T1+A([0,-.03,-.005]),D0+A([-.030,-.20,-.085]),T2,D0+A([-.018,-.46,-.135]),D0+A([-.034,-.60,-.150])],.038,.0080,wQ,70)
# ---- chaussettes roulées, bottines lacées
for s,e in both:
    k,a=J['lowerleg01.'+e],J['foot.'+e];fv=b.V[b.W[:,b.idx['foot.'+e]]>.4];cx=(fv[:,0].min()+fv[:,0].max())/2;z0,z1=fv[:,2].min(),fv[:,2].max()
    bottine(b,e,a+A([0,.012,0]),k,None,cx,z0-.006,z1+.012,'cuir_b','gomme',haut=.30,l=.80,bout=0.,oct=.0060)
    for t,o_ in((.60,.0185),(.545,.0205)):V,F=b.shell(k,a,fw,(-180,180),(t,t+.075),off=lambda u,v,o_=o_:o_+.0065*np.sin(np.clip(v,0,1)*math.pi)+.0016*np.cos(u*math.pi*17),n=(68,5),wrap=True,smooth=.6,mods=[sol(.006)]);b.add(V,F,'laine_c','lowerleg01.'+e)
    ax=nz(a-k) # lacets
    fz=lambda y:(lambda r:r[0][2] if r[0] else a[2]+.05)(BT[e].ray_cast(Vector((a[0]*.9+cx*.1,y,a[2]+.4)),Vector((0,0,-1))))
    P=b.parts[-5] if False else None
    B_=[q for q in b.parts if q[2]=='cuir_b'][-1];bt=BVHTree.FromPolygons([tuple(v) for v in B_[0]],B_[1])
    def fz(x,y):r=bt.ray_cast(Vector((x,y,a[2]+.4)),Vector((0,-.0,-1)));return A(r[0])+A(r[1])*.0008 if r[0] else None
    for i in range(5):
        y=a[1]+.030+i*.0150;p0,p1=fz(a[0]-.014,y),fz(a[0]+.014,y+.010);q0,q1=fz(a[0]+.014,y),fz(a[0]-.014,y+.010);c0=fz(a[0],y+.005)
        for u_,v_ in((p0,p1),(q0,q1)):
            if u_ is not None and v_ is not None and c0 is not None:v,f=sweep([u_,c0+A([0,0,.0012]),v_],.0021,n=5);b.add(v,f,'laine_c',(lambda P,W,ix,e=e,a=a:(W.__setitem__((slice(None),ix['foot.'+e]),1-ss(a[1]+.002,a[1]+.062,P[:,1])),W.__setitem__((slice(None),ix['lowerleg01.'+e]),ss(a[1]+.002,a[1]+.062,P[:,1])))),1,70)
# ---- tête : cagoule, et le masque de Low Ruins : une grande visière ovale, noire en haut ; en bas, un petit sourire
head(sdf(lambda P:np.minimum(S.ell(P,(0,.010,-.014),(.083,.107,.097)),S.cap(P,(0,-.04,-.014),(0,-.14,-.030),.046,.040)),(-.1,-.20,-.13),(.1,.13,.1),.010,.8),'cagoule')
def vis(X,Y,e=0.):
    """X, Y dans le disque unité ; l'ovale se resserre vers le menton."""
    m=1-.2*Y*Y if Y<0 else 1.;z=math.sqrt(max(.03,1-X*X-Y*Y*.96));return A([X*(.0885+e)*m,Y*(.112+e)-.006,z*(.099+e)+.012])
def bande_v(y0,y1,mat): # une tranche du visage : le fondu du noir vers la peau, en aplats
    n=30;L=[]
    for y in np.linspace(y0,y1,max(2,int(abs(y1-y0)/.05)+1)):xm=.915*math.sqrt(max(0,1-(y/.895)**2));L.append([vis(xm*u,y) for u in np.linspace(-1,1,n+1)])
    V=A(L).reshape(-1,3);F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(L)-1) for j in range(n)];nn=normals(V,F);head((V,F if nn[:,2].mean()>0 else [q[::-1] for q in F]),mat,1,80)
YB=[.894,-.06,-.125,-.185,-.25,-.32,-.894]
for k in range(6):bande_v(YB[k],YB[k+1],('nuit','v1','v2','v3','v4','peau')[k])
W_=lambda x,y,e=.0008:vis(x,y,e)
for s_ in(1,-1): # les joues
    P=[W_(s_*.44,-.47)]+[W_(s_*.44+math.sin(a)*.125,-.47+math.cos(a)*.075) for a in np.linspace(0,2*math.pi,21)[:-1]];f=[(0,1+i,1+(i+1)%20) for i in range(20)];nn=normals(A(P),f);head((A(P),f if nn[:,2].mean()>0 else [q[::-1] for q in f]),'joue',1,80)
q=crv([W_(x,y,.0012) for x,y in((-.245,-.475),(-.16,-.560),(0,-.605),(.16,-.560),(.245,-.475))],22);head(sweep(q,.0021*np.sin(np.linspace(.35,math.pi-.35,22))**.6,.0010,6,up=(0,0,1)),'bouche',1,80)
q=crv([W_(x,y,.0010) for x,y in((-.11,-.625),(0,-.650),(.11,-.625))],10);head(sweep(q,.0026*np.sin(np.linspace(.2,math.pi-.2,10)),.0008,6,up=(0,0,1)),'levre',1,80)
q=[W_(x,-.335,.0010) for x in np.linspace(-.055,.055,7)];head(sweep(q,.0018*np.sin(np.linspace(.2,math.pi-.2,7)),.0008,6,up=(0,0,1)),'ombre_p',1,80)
# reflets du verre : une fenêtre de ciel en haut, un fil au bord
def reflet(P,mat):
    P=A(P);c=P.mean(0);n=len(P);V=[W_(*c,.0016)]+[W_(*(c+(p-c)*k),.0016) for k in(.5,1.) for p in P];F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)];nn=normals(A(V),F);head((A(V),F if nn[:,2].mean()>0 else [q[::-1] for q in F]),mat,1,80)
reflet([(-.62,.56),(-.40,.70),(-.14,.76),(-.24,.40),(-.46,.34),(-.66,.26)],'reflet_b');reflet([(-.07,.77),(.03,.77),(-.09,.42),(-.18,.42)],'reflet_c')
head(sweep(crv([W_(x,y,.0016) for x,y in((.70,.44),(.79,.18),(.80,-.10),(.73,-.36))],16),.0020*np.sin(np.linspace(.2,math.pi-.2,16))+.0002,.0006,6,up=(1,0,.6)),'reflet',1,80)
# le joint de caoutchouc et ses rivets
bo=[vis(math.sin(a)*.905,math.cos(a)*.885)*A([1.022,1.018,1])+A([0,0,.002]) for a in np.linspace(.98,2*math.pi-.98,81)];head(sweep(bo,.0082,.0088,12,up=(0,0,1)),'caoutchouc',1,60)
for k in range(10):a=1.25+(2*math.pi-2.5)*k/9;p=A(vis(math.sin(a)*.905,math.cos(a)*.885))*A([1.022,1.018,1]);v,f=ball(.0036,9,7);head((v+p+nz(A([math.sin(a)*.5,math.cos(a)*.5,1]))*.0085,f),'acier')
V=[];F=[] # la jupe du masque, vers l'arrière
for i,a in enumerate(np.linspace(1.0,2*math.pi-1.0,49)):p=A(vis(math.sin(a)*.905,math.cos(a)*.885))*A([1.022,1.018,1]);V+=[p,p*A([1.0,.985,1])+A([0,0,-.030]),A([p[0]*.93,p[1]*.93,p[2]-.058])]
F=[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(48) for j in range(2)];head(bl(V,F,[sol(.003,0)]),'gomme',1,70)
# deux filtres au bas des joues, la soupape au menton, les sangles
for s in(1,-1):
    ax=nz(A([s*.72,-.36,.60]));o2=A([s*.070,-.090,.044]);L=lambda pr,n=30:(place(lathe(pr,n)[0],o2,y=ax),lathe(pr,n)[1])
    head(L([(.0205,-.012),(.0215,.0),(.0228,.004),(.0228,.026),(.0215,.0285)]),'filtre',1,32);head(L([(.0232,.0265),(.0256,.0280),(.0256,.0345),(.0236,.0365),(.0150,.0365)]),'gomme',1,32);head(L([(.0150,.0355),(.0150,.0400),(.0128,.0420),(.0020,.0424)]),'acier',1,32)
    for y in(.009,.015,.021):v,f=torus(.0229,.0010,30,5);head((place(v+A([0,y,0]),o2,y=ax),f),'filtre',.75,80)
    q=crv([(s*.088,.020,.040),(s*.1015,.018,-.010),(s*.094,.012,-.065),(s*.030,.008,-.116),(0,.008,-.121)],16);head(strap(q,.012,.0032,nz(A(q)*A([1,0,1]))),'gomme',1,60)
v,f=lathe([(.0125,0),(.0130,.004),(.0130,.012),(.0100,.0145),(.0030,.015)],22);head((place(v,A([0,-.122,.062]),y=nz(A([0,-.45,1]))),f),'filtre',1,30)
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
calo=lambda a,v,e=0.:A([math.sin(a)*(.0955+e)*math.sin(v*math.pi/2)**.80,.022+(.112+e)*sg_(math.cos(v*math.pi/2)),math.cos(a)*(.106+e)*math.sin(v*math.pi/2)**.80-.012])
n,m=72,12;V=[calo(i/n*2*math.pi,max(1e-3,j/m)*(1.12 if abs(math.sin(i/n*math.pi))>.50 else .80)) for i in range(n) for j in range(m+1)];F=[(i*(m+1)+j,i*(m+1)+j+1,((i+1)%n)*(m+1)+j+1,((i+1)%n)*(m+1)+j) for i in range(n) for j in range(m)];V,F=weld(V,F,2e-4);head(bl(V,F,[sol(.003,-1)]),'cheveux',.72,60)
yT=H([0,.02,0])[1];yB=yb-.045 # du haut des oreilles jusqu'aux hanches
def rideau(a,y,e=0.):
    """La nappe des cheveux : elle suit le crâne, puis tombe droit le long du dos."""
    t=float(np.clip((yT-y)/(yT-yB),0,1));k=float(ss(hc[1]-.05,yn-.03,y));a=math.pi+(a-math.pi)*(1-.40*k);sx,cz=math.sin(a),math.cos(a);rx=.1085+e+.030*k-.010*float(ss(.7,1,t));rz=.121+e+.118*k-.030*float(ss(.55,1,t));return A([sx*rx,y,hc[2]-.010+cz*rz])
def brin(a,y1,w,e,c,tors=0.,pointe=.30,mt='cheveux'):
    """Une mèche plate, posée sur la nappe, effilée au bout ; un anneau clair en haut, comme dans les dessins animés."""
    q=[H(calo(a,v,.004+e)) for v in(.06,.22,.42,.62,.82)];N_=[A([math.sin(a)*v,1.2-v,math.cos(a)*v]) for v in(.06,.3,.6,.9,1.1)]
    ys=np.linspace(q[-1][1]-.03,y1,17)
    for i,y in enumerate(ys):t=i/16;aa=a+tors*math.sin(t*2.6)*.05;q.append(rideau(aa,y,e));N_.append(A([math.sin(aa),.05,math.cos(aa)]))
    q=gaussian_filter(A(q),(1.0,0),mode='nearest');n=len(q);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];t=L/L[-1];W=w*(.30+.70*np.minimum(1,t*5))*np.clip((1-t)/pointe,0,1)**.62+.0006
    sh=A([[-1,-.10],[-.62,.50],[0,.72],[.62,.50],[1,-.10],[0,-.45]]);V,F=sweep(q,W,np.maximum(W*.20,.0012),shape=sh,up=A(N_));k=len(sh);T_=np.repeat(t,k)[:len(V)];Y_=np.repeat(q[:,1],k)[:len(V)];C=np.full(len(V),c);C[:len(T_)]=c+.16*np.exp(-((Y_-(yT+.040))/.016)**2)-.10*ss(.55,.0,T_*4)
    b.add(V,F,mt,wh,np.clip(C,0,1.12),60)
for c_,(N_,am_,w_,e_,cc) in enumerate(((22,2.10,.0225,-.003,.74),(26,2.06,.0190,.002,.86),(24,1.98,.0175,.0065,.93))):
    for i in range(N_):
        u=(i+.5)/N_*2-1;a=math.pi+u*am_+R1.normal()*.012;y1=yB+.045*abs(u)**2+(.030,.012,.0)[c_]+.055*(R1.rand()-.35)+.10*float(ss(.80,1.,abs(u)));brin(a,y1,w_*(.85+.30*R1.rand()),e_,cc+.07*R1.rand()*(1 if i%2 else -1),R1.normal(),mt='cheveux_o' if c_==0 or i%4==1 else 'cheveux')
# la frange : des mèches droites, taillées en pointe, qui tombent sur le haut de la visière
for i,(x,L_,w) in enumerate(((-.083,.074,.0175),(-.060,.040,.0150),(-.041,.046,.0145),(-.022,.036,.0140),(-.003,.044,.0145),(.016,.037,.0140),(.035,.046,.0145),(.054,.039,.0150),(.080,.070,.0175),(-.050,.055,.0065),(-.012,.052,.0060),(.026,.053,.0060),(.064,.058,.0065),(-.070,.066,.0060))):
    a=x*12.2;q=[H(calo(a*.45,.10,.006)),H(calo(a*.75,.35,.009)),H(calo(a,.58,.013))];y0=q[-1];N_=[(0,1,.2),(x*4,.8,.7),(x*7,.4,1)]
    for v in np.linspace(.2,1,8):X=x*1.03/.0885;Y=.74-v*L_*8.2+.10*(1-abs(X));p=A(vis(X*.93,min(.93,max(-.2,Y)),.0190-.006*v));p[1]=.074-v*L_*.92-.020*abs(X)**2;q.append(H(p));N_.append((x*8,.15,1))
    q=gaussian_filter(A(q),(.8,0),mode='nearest');n=len(q);t=np.linspace(0,1,n);W=w*(.35+.65*np.minimum(1,t*3))*np.clip((1-t)/.38,0,1)**.7+.0005;sh=A([[-1,-.10],[-.62,.50],[0,.72],[.62,.50],[1,-.10],[0,-.45]]);V,F=sweep(q,W,np.maximum(W*.22,.0012),shape=sh,up=A(N_));Y_=np.repeat(q[:,1],6)[:len(V)];C=np.full(len(V),.90+.07*(i%3));C[:len(Y_)]+=.14*np.exp(-((Y_-(yT+.046))/.012)**2);b.add(V,F,'cheveux_o' if i%5==3 else 'cheveux','head',np.clip(C,0,1.12),60)
# deux pans devant les épaules, de chaque côté du masque
wm=lambda P,W,ix:(W.__setitem__((slice(None),ix['head']),ss(yn-.06,yn+.06,P[:,1])+1e-4),W.__setitem__((slice(None),ix['spine01']),1-ss(yn-.06,yn+.06,P[:,1])))
for s in(1,-1):
    for i in range(7):
        k_=i/6;a=s*(1.02+.62*k_);LL=((.33,.37,.31,.35,.29,.33,.30) if s<0 else (.20,.23,.21,.25,.22,.26,.24))[i];q=[H(calo(a,v,.007)) for v in(.10,.35,.62,.88)];N_=[(s*.2,1,.2),(s*.6,.7,.4),(s*.9,.3,.5),(s,.1,.4)];p0=A(q[-1])
        for v in np.linspace(.10,1,13):y=p0[1]-LL*v;ep_=float(ss(yn+.075,yn-.02,y));q.append(A([s*(.1085-.004*k_+.018*ep_-.010*v),y,p0[2]*(1-.25*v)+.040*ep_*(1-.6*k_)+.012*v]));N_.append((s,.05,.55-.5*k_))
        q=gaussian_filter(A(q),(1.,0),mode='nearest');n=len(q);t=np.linspace(0,1,n);W=(.0160,.0130,.0155,.0125,.0155,.0140,.0155)[i]*(.4+.6*np.minimum(1,t*4))*np.clip((1-t)/.30,0,1)**.65+.0005;V,F=sweep(q,W,np.maximum(W*.22,.0012),shape=A([[-1,-.10],[-.62,.50],[0,.72],[.62,.50],[1,-.10],[0,-.45]]),up=A(N_));b.add(V,F,'cheveux',wm,.84+.13*R1.rand(),60)
# la natte, à gauche : de gros anneaux de cheveux, un grand noeud rouge
q=crv([H((.100,-.040,.052)),H((.106,-.088,.058)),A([.118,yn-.012,.088]),A([.118,yn-.085,.104]),A([.112,yn-.150,.112]),A([.108,yn-.200,.112])],8);TG=nz(np.gradient(A(q),axis=0))
for i in range(8):
    R_=.0205*(1-.045*i);v,f=ball(1.,16,11,(R_,.0385*(1-.03*i),R_*.92))
    v=A(v);gr=1+.07*np.cos(np.arctan2(v[:,2],v[:,0])*7);v[:,0]*=gr;v[:,2]*=gr;b.add(place(rot(v,(0,0,1),14 if i%2 else -14),q[i],y=-TG[i]),f,'cheveux' if i%2 else 'cheveux_o',wm,1.,60)
e=q[-1]+A([0,-.022,.002])
for i in range(9):u=R1.normal(size=3)*.35;P=crv([e,e+A([u[0]*.012,-.016,u[2]*.012]),e+A([u[0]*.022,-.040,u[2]*.02+.002])],7);V,F=sweep(P,.0050*(1-np.linspace(0,1,7)**2)+.0004,.0030,6);b.add(V,F,'cheveux',wm,.95,60)
def noeud(c,n,up,sc,bone):
    M=lambda P:place(np.asarray(P)*sc,c,z=n,y=up)
    for s in(1,-1):
        V,F=sweep(crv([(0,0,0),(s*.018,.010,.006),(s*.040,.012,.010),(s*.044,-.002,.008),(s*.030,-.010,.004),(s*.010,-.004,.0),(0,0,0)],26),.0130,.0016,6,up=(0,0,1));V,F=sweep(crv([(0,0,.0),(s*.022,.016,.010),(s*.046,.012,.008),(s*.046,-.010,.004),(s*.022,-.012,.0),(0,0,0)],26),.0026,.0125,shape=A([[-1,-1],[1,-1],[1,1],[-1,1]]),up=(0,0,1));b.add(M(V),F,'ruban',bone,1,60)
        V,F=strap(crv([(0,-.002,.002),(s*.012,-.022,.008),(s*.020,-.050,.006),(s*.030,-.078,.010)],12),.017,.0016,A([[s*.2,0,1]]*12));b.add(M(V),F,'ruban',bone,1,60)
    v,f=ball(.0085,12,8,(1,1.1,.9));b.add(M(v+A([0,0,.005])),f,'ruban',bone)
noeud(e+A([.002,.006,.010]),nz(A([.55,0,1])),(0,1,0),1.35,wm)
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
 nuit=dict(c='#07080c',r=.6,ao=0,gros=9),v1=dict(c='#241b20',r=.6,ao=0,gros=9),v2=dict(c='#4a393a',r=.6,ao=0,gros=9),v3=dict(c='#7c625d',r=.6,ao=0,gros=9),v4=dict(c='#ab8c81',r=.6,ao=0,gros=9),peau=dict(c='#d9b8a8',r=.6,ao=0,gros=9),joue=dict(c='#dba196',r=.6,ao=0,gros=9),bouche=dict(c='#7c2a36',r=.6,ao=0),levre=dict(c='#c98a80',r=.6,ao=0),ombre_p=dict(c='#a87c70',r=.6,ao=0),reflet=dict(c='#8ea6b4',r=.1,ao=0,gros=9),reflet_b=dict(c='#1c2a35',r=.1,ao=0,gros=9),reflet_c=dict(c='#2c3f4c',r=.1,ao=0,gros=9),acier=dict(c='#878d95',r=.35,m=.9,k='metal'),filtre=dict(c='#566052',r=.6,k='laque'),cheveux=dict(c='#f1f2f8',r=.46,k='poil',ds=True,aok=.42),cheveux_o=dict(c='#c6ccda',r=.46,k='poil',ds=True,aok=.42),petale=dict(c='#e0101c',r=.6,ds=True),tige=dict(c='#3f6a3a',r=.7))
del M_['or_'];M_['or']=dict(c='#c79a45',r=.28,m=.95)
g=[[14,24,16],[34,44,30]];pose=dict(y=-.004,rot=dict(root=[0,-4,0],spine03=[1,2,0],spine01=[0,2,0],neck01=[2,0,2],head=[3,5,4]),aim={'clavicle_L':['upperarm01_L',[1,.04,0]],'clavicle_R':['upperarm01_R',[-1,.04,0]],'upperarm01_L':['lowerarm01_L',[.24,-1,.0]],'lowerarm01_L':['wrist_L',[.05,-1,.16]],'upperarm01_R':['lowerarm01_R',[-.24,-1,.0]],'lowerarm01_R':['wrist_R',[-.05,-1,.16]]},pieds=dict(L=dict(x=.045,z=.02,yaw=8,genou=[.04,0,1]),R=dict(x=-.045,z=-.01,yaw=-8,genou=[-.04,0,1])),main=dict(R=dict(d=[-.02,-.98,.18],up=[0,.18,.98],poing=g),L=dict(d=[.02,-.98,.18],up=[0,.18,.98],poing=g)))
if __name__=='__main__':b.export('out/soeur.glb',M_,extra,meta=dict(pose=pose,pts=dict(canon=bouche(b))))
