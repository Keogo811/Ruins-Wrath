from kit import *
from corps import *
b=femme();J=b.J;hc=b.hc;K=1.07
H=lambda P:np.asarray(P)*K+hc+A([0,.006,-.010])
def head(VF,mat,c=1.,cr=38):b.add(H(VF[0]),VF[1],mat,'head',c,cr)
both=((1,'L'),(-1,'R'));l=b.lk;R1=np.random.RandomState(7)
# ---- combinaison sombre et ajustée
tr=(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))>.62)&(b.V[:,1]<J['neck01'][1]-.055)&(b.V[:,1]>J['root'][1]+.02)
V,F=b.region(~tr&(l['head']<.5)&(l['foot']<.55)&(l['finger']<.5),.0025,[sub(1)],lambda V:plis(b,.22)(V));V,F=bl(V,F,[dec(.55)]);b.add(V,F,'soie')
V,F=b.region((l['finger']+l['wrist'])>.4,.0024,[sub(1)]);V,F=bl(V,F,[dec(.6)]);b.add(V,F,'soie')
ch=b.V[b.dom==b.idx['spine01']];P0=A([0,J['root'][1]-.02,.02]);P1=A([0,J['neck01'][1],-.012]);fw=(0,0,1)
def TT(th,t,**k):return b.shell(P0,P1,fw,th,t,**k)
yn=J['neck01'][1]
# ---- cuirasse (do) : rangs de laçage rouge, plaque haute ornée, taille croisée, pompons
TH=112
def Gr(th,t0,t1,off,n,**k):
    TT(th,(t0,t1),off=off,n=n,mods=[],**k);return b.grid.copy()
top_=lambda u:.905-.20*abs(u*TH/82)**2.0 if abs(u*TH)<74 else .905-.20*(74/82)**2+.0*u
HB=lambda a:.905-.215*(abs(a)/82)**2.2-.018*math.exp(-(a/20)**2) if abs(a)<76 else .905-.215*(76/82)**2.2
FULL_=TT((-180,180),(lambda u:.10,lambda u:.92),off=.0115,n=(120,60),smooth=(2.0,2.0),plein=5,cap=.150,wrap=True,mods=[]);GF=b.grid.copy()
def PF(a,t):
    x=((a+180)%360)/360*120;y=np.clip((t-.10)/.82*60,0,59.999);i=int(x);j=int(y);fx,fy=x-i,y-j;i2=min(i+1,120);return (GF[i,j]*(1-fx)+GF[i2,j]*fx)*(1-fy)+(GF[i,j+1]*(1-fx)+GF[i2,j+1]*fx)*fy
def NF(a,t):
    n=nz(np.cross(PF(a+3,t)-PF(a-3,t),PF(a,min(.915,t+.012))-PF(a,max(.105,t-.012))));p=PF(a,t);return n if n@(p-A([0,p[1],0]))>0 else -n
def bande(a0,a1,t0,t1,mat,e0,e1,bone,nu=None,cotes=0,am=0.,m=3,arq=.0):
    """Bande horizontale ; cotes = nombre de cordons verticaux en relief."""
    nu=nu or max(12,int((a1-a0)/6));nu=max(nu,cotes*4);V=[];F=[]
    for i in range(nu+1):
        u=i/nu;a=a0+(a1-a0)*u;h=am*abs(math.sin(u*cotes*math.pi))**.6 if cotes else 0.
        for q in range(m+1):
            t=t0+(t1-t0)*q/m+arq*math.cos(math.radians(a))*0;tb=math.sin(math.pi*min(1,max(0,q/m)));V.append(PF(a,t)+NF(a,t)*(e0+(e1-e0)*q/m+h*(.45+.55*tb)))
    for i in range(nu):
        for q in range(m):F.append((i*(m+1)+q,(i+1)*(m+1)+q,(i+1)*(m+1)+q+1,i*(m+1)+q+1))
    b.add(V,F,mat,bone,1,50)
wT=lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(P0[1]+.27*(P1[1]-P0[1]),P0[1]+.44*(P1[1]-P0[1]),P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(P0[1]+.27*(P1[1]-P0[1]),P0[1]+.44*(P1[1]-P0[1]),P[:,1])))
bo=lambda t:wT
# doublure sombre : fait les interlignes noirs
V=[];F=[];na=120
for i in range(na+1):
    a=-180+360*i/na
    for q in range(26):t=.12+(max(.13,HB(a) if abs(a)<100 else .80)-.12)*q/25;V.append(PF(a,t)+NF(a,t)*.001)
F=[(i*26+q,(i+1)*26+q,(i+1)*26+q+1,i*26+q+1) for i in range(na) for q in range(25)];b.add(V,F,'laque_n',lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(P0[1]+.27*(P1[1]-P0[1]),P0[1]+.44*(P1[1]-P0[1]),P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(P0[1]+.27*(P1[1]-P0[1]),P0[1]+.44*(P1[1]-P0[1]),P[:,1]))),1,60)
# rangs lacés du buste : devant jusqu'aux aisselles, puis tour complet
R_T=np.linspace(.355,.735,8);dt=R_T[1]-R_T[0]
for k,t in enumerate(R_T):
    am_=180 if t<.555 else 82*((.905-t-dt*.85)/.215)**(1/2.2)*.985
    seg=((-am_,am_),) if am_==180 else ((-am_,am_),(128,232))
    for a0,a1 in seg:
        w=(a1-a0)/360;bande(a0,a1,t,t+dt*.30,'blanc',.0030,.0034,bo(t),m=1);bande(a0,a1,t+dt*.26,t+dt*.90,'cordon_r',.0030,.0022,bo(t),cotes=int(118*w*1.05),am=.0024)
# plaque haute : laque blanche, fleurs rouges, liseré et rivets d'or
def plq(a0,a1,f0,f1,mat,e,bone):
    nu,m=30,8;V=[PF(a0+(a1-a0)*i/nu,f0(a0+(a1-a0)*i/nu)+(f1(a0+(a1-a0)*i/nu)-f0(a0+(a1-a0)*i/nu))*q/m) for i in range(nu+1) for q in range(m+1)];V=[p+e*nz(p-A([0,p[1],-.02])) for p in V];F=[(i*(m+1)+q,(i+1)*(m+1)+q,(i+1)*(m+1)+q+1,i*(m+1)+q+1) for i in range(nu) for q in range(m)];v,f=bl(V,F,[sol(.0034),bev(.0012,1)]);b.add(v,f,mat,bone);return V,nu,m
AP=46;V,nu,m=plq(-AP,AP,lambda a:.742+.006*(a/AP)**2,lambda a:.905-.030*abs(a/AP)**1.6-.026*math.exp(-(a/17)**2)+.012*abs(a/AP)**6,'blanc',.0032,'spine01')
E_=[V[i*(m+1)+m] for i in range(nu+1)]+[V[nu*(m+1)+q] for q in range(m-1,-1,-1)]+[V[i*(m+1)] for i in range(nu-1,-1,-1)]+[V[q] for q in range(1,m+1)];v,f=sweep(A(E_)+A([0,0,.0030]),.0030,.0024,6,up=fw);b.add(v,f,'or','spine01',1,70)
for a in(-34,-17,0,17,34):p,n=PF(a,.757),NF(a,.757);v,f=lathe([(.0050,0),(.0050,.002),(.0025,.004)],8);b.add(place(v,p+n*.0062,y=n),f,'or','spine01',1,50)
def fleur(p,n,R_,bone,rz=0):
    for k in range(5):v,f=slab([(0,.12),(.36,.52),(.27,1.),(0,.86),(-.27,1.),(-.36,.52)],.18,[]);b.add(place(rot(A(v)*R_*A([1,1,.6]),(0,0,1),k*72+rz),p+n*.0074,z=n,y=(0,1,0)),f,'rouge_l',bone,1,25)
    v,f=ball(R_*.24,7,5,(1,1,.6));b.add(place(v,p+n*.0080,z=n,y=(0,1,0)),f,'or',bone)
for a,t,R_,z_ in((-28,.812,.0105,10),(27,.806,.0110,40),(-12,.836,.0075,25),(13,.838,.0080,0),(0,.796,.0115,15),(-37,.846,.0070,0),(38,.842,.0070,20)):fleur(PF(a,t),NF(a,t),R_,'spine01',z_)
# taille : lames blanches, laçage en croix
for k,t in enumerate(np.linspace(.128,.318,5)):
    d_=.050;bande(-180,180,t,t+d_*.90,'blanc' if k!=0 else 'rouge_l',.0055-.0004*k,.0040-.0004*k,bo(t),nu=72,m=2)
    for a in np.arange(-180,180,15)+(7.5 if k%2 else 0):
        for sg in(1,-1):
            q=[PF(a-sg*3.1,t+d_*.14)+NF(a,t+.02)*.0068,PF(a,t+d_*.45)+NF(a,t+.02)*.0084,PF(a+sg*3.1,t+d_*.76)+NF(a,t+.02)*.0064];v,f=sweep(q,.0026,.0013,4,up=NF(a,t+.02));b.add(v,f,'cordon_r',bo(t),1,70)
# pompons (agemaki)
for s in(1,-1):
    a,t=s*31,.690;p,n=PF(a,t),NF(a,t);p=p+n*.0075;v,f=lathe([(.0075,0),(.0080,.002),(.0055,.005)],12);b.add(place(v,p,y=n),f,'or','spine01')
    for sg in(1,-1):
        v,f=sweep(crv([p+n*.004,p+n*.009+A([sg*.016,.006,0]),p+n*.008+A([sg*.021,-.006,0]),p+n*.005+A([0,-.004,0])],12),.0020,n=5,up=n);b.add(v,f,'or','spine01',1,70)
    q=[p+n*.005,p+n*.009+A([0,-.018,0]),p+n*.010+A([0,-.034,0])];v,f=sweep(q,.0022,n=5,up=n);b.add(v,f,'or','spine01',1,70);c=q[-1];v,f=lathe([(.0055,.006),(.0085,.002),(.0078,-.004),(.0110,-.030),(.0125,-.052),(.0100,-.054)][::-1],14);b.add(A(v)+c,f,'pompon','spine01',1,60);v,f=torus(.0082,.0018,14,5);b.add(v+c+A([0,-.003,0]),f,'or','spine01',1,80)
# gorgerin (nodowa)
for q_,(a_,b_) in enumerate(((.925,.985),(.885,.935),(.845,.895))):
    V,F=TT((-42+q_*3,42-q_*3),(lambda u,a_=a_:a_+.030*u*u,lambda u,b_=b_:b_+.030*u*u),off=.0165-.002*q_*0+.0015*(2-q_),n=(24,4),smooth=1.8,plein=3,mods=[sol(.003),bev(.001,2)]);b.add(V,F,'rouge_l' if q_==2 else 'blanc','spine01');g=b.grid
    for k in range(2,23,3):V,F=sweep([g[k,0]+A([0,-.002,.003]),g[k,2]+A([0,0,.0045]),g[k,4]+A([0,0,.0035])],.0019,.0011,5,up=fw);b.add(V,F,'cordon_b' if q_==2 else 'cordon_r','spine01',1,70)
# bretelles et col montant
for s,e in both:
    q=[];n=[]
    for w in np.linspace(-1,1,17):
        an=w*66;o=A([s*.066,yn-.115,-.01]);d=A([0,math.cos(math.radians(an)),math.sin(math.radians(an))]);r=b.bvh.ray_cast(Vector(o),Vector(d))[3] or .1;q.append(o+d*(r+.010));n.append(d)
    V,F=strap(gaussian_filter(A(q),(1.2,0)),.030,.0045,A(n));b.add(V,F,'blanc','spine01')
V,F=b.shell(J['neck01']-A([0,.012,.004]),J['head'],fw,(-180,180),(lambda u:.0,lambda u:.40-.10*math.cos(u*math.pi)),off=.0055,n=(32,4),wrap=True,smooth=1.5,mods=[sol(.003),bev(.001,2)]);b.add(V,F,'blanc','neck01')
V,F=sweep(np.r_[b.grid[:,-1],b.grid[:1,-1]],.0026,n=6);b.add(V,F,'rouge_l','neck01',1,70)
# ---- obi, noeud, tassettes lacées
yb=J['root'][1]+.035;at=anneau(b,yb,.0125,.050,.006,'rouge_s','root',cz=.015);anneau(b,yb,.0185,.010,.0045,'or','root',cz=.015)
wj=jupe(b,yb,.70,.60,.045,cz=.0)
def tass(ac,wa,bone_s,N_=5):
    t_w=lambda P,W,ix,s=bone_s:(W.__setitem__((slice(None),ix['root']),.5),W.__setitem__((slice(None),ix['upperleg01.'+s]),.5))
    def f(u,d):a=ac+u*wa/2*(1+.10*d/.2);p,n=at(a);return p+n*(.004+.36*d-.25*d*d)+A([0,-.012-d,0]),n
    def bd(d0,d1,mat,e,cotes=0,am=0.,m=2):
        nu=max(8,cotes*4);V=[];F=[]
        for i in range(nu+1):
            u=i/nu*2-1;h=am*abs(math.sin(i/nu*cotes*math.pi))**.6 if cotes else 0
            for q in range(m+1):p,n=f(u,d0+(d1-d0)*q/m);V.append(p+n*(e+h*(.5+.5*math.sin(math.pi*q/m))))
        for i in range(nu):
            for q in range(m):F.append((i*(m+1)+q,i*(m+1)+q+1,(i+1)*(m+1)+q+1,(i+1)*(m+1)+q))
        b.add(V,F,mat,t_w,1,50)
    L0=.058;h=.0305;tot=L0+h*N_;bd(-.004,tot+.010,'laque_n',0.,m=6);bd(.0,L0*.94,'cordon_r',.0016,15,.0024)
    for k in range(N_):bd(L0+h*k,L0+h*k+h*.34,'blanc',.0030);bd(L0+h*k+h*.32,L0+h*k+h*.92,'cordon_r',.0022,16,.0024)
    bd(tot,tot+.012,'rouge_l',.0034)
    for s_ in(1,-1):v,f_=sweep([f(s_*1.0,d)[0]+f(s_,d)[1]*.0030 for d in np.linspace(0,tot+.010,7)],.0022,.0022,5,up=f(s_,.1)[1]);b.add(v,f_,'or',t_w,1,70)
for ac,wa,s_ in((29,48,'L'),(-29,48,'R'),(82,50,'L'),(-82,50,'R'),(135,48,'L'),(-135,48,'R')):tass(ac,wa,s_)
# hakama fendu : deux pans devant, traîne derrière
fl=lambda f,a:(lambda i,q:a*q**.8*(math.sin(i*f)+.35*math.sin(i*f*2.3+1+q*2)))
drape(b,at,yb-.012,118,242,lambda u:.895-.13*abs(u)**1.5,lambda q,a:.022+.235*q**1.05,fl(44,.020),'rouge_s',wj,70,18,back=.04)
for s in(1,-1):drape(b,at,yb-.012,s*62,s*112,lambda u,s=s:.70+.14*u,lambda q,a:.022+.205*q**1.0,fl(22,.014),'rouge_s',wj,34,16)
# noeud d'obi et rubans
p,n=at(180);
for s in(1,-1):
    pts=crv([p+n*.02,p+n*.07+A([s*.03,-.10,0]),p+n*.10+A([s*.06,-.30,0]),p+n*.15+A([s*.075,-.52-.05*s,0])],20);V,F=sweep(pts,np.linspace(.012,.026,20),.0012,shape=SQ,up=n,roll=np.linspace(0,s*.7,20));b.add(V,F,'rouge_s',wj,1,70)
v,f=ball(.022,12,8,(1.1,1,.8));b.add(v+p+n*.022,f,'or','root')
# ---- épaulière unique (sode), à gauche
a0,a1=J['upperarm01.L'],J['lowerarm01.L'];d=nz(a1-a0);o=nz(A([1,.75,0])-d*(A([1,.75,0])@d));V,F=b.shell(a0-d*.045,a1,o,(-92,92),(lambda u:.02+.06*u*u,lambda u:.36-.10*u*u),off=lambda u,v:.016+.017*np.sin(np.pi*np.clip(v*.7+.1,0,1)),n=(26,12),smooth=2.4,mods=[sol(.0045),bev(.002,2)]);b.add(V,F,'blanc','upperarm01.L');g=b.grid
V,F=sweep(g[1:-1,-1],.0032,n=6,up=o);b.add(V,F,'rouge_l','upperarm01.L',1,70)
ps=a0+o*(np.linalg.norm((b.bvh.ray_cast(Vector(a0+d*.03),Vector(o))[0] or Vector(a0))-Vector(a0))+.030)+d*.012;lames(b,ps,o,-d,.146,.285,9,.044,.050,'blanc','cordon_r','upperarm01.L',tilt=2.2,liens=7,bout='rouge_l',courbe=.014,ep=.004)
v,f=lathe([(.012,0),(.0135,.0015),(.0135,.003),(.009,.0055),(.003,.0062)],20);b.add(place(v,ps+o*.006-d*.004,y=o),f,'or','upperarm01.L')
# ---- brassards (kote), gants
for s,e in both:
    a1,w1=J['lowerarm01.'+e],J['wrist.'+e];u0=J['upperarm01.'+e];f_=nz(w1-a1);ob=-b.hand[e]['n'];ob=nz(ob-f_*(ob@f_))
    V,F=b.shell(a1,w1,ob,(-92,92),(lambda u:.10+.10*u*u,lambda u:1.0-.05*u*u),off=lambda u,v:.0075+.004*np.exp(-(u/.12)**2),n=(24,14),smooth=1.8,mods=[sol(.0032),bev(.0013,2)]);b.add(V,F,'blanc','lowerarm01.'+e);g=b.grid
    for j in(1,-2):V,F=sweep(g[:,j]+(g[:,j]-(a1+np.outer((g[:,j]-a1)@f_,f_)))*.09,.0022,n=5,up=ob);b.add(V,F,'or','lowerarm01.'+e,1,70)
    for t in(.34,.52,.70):V,F=b.shell(a1,w1,ob,(-180,180),(t,t+.022),off=.0135,n=(26,1),wrap=True,mods=[sol(.0022),bev(.0007,1)]);b.add(V,F,'cordon_r','lowerarm01.'+e)
    v,f=ball(1,14,9,(.028,.034,.017));bk=nz(-(f_-nz(a1-u0)*(f_@nz(a1-u0))));b.add(place(v,a1+bk*.024,z=bk,y=u0-a1),f,'blanc','lowerarm01.'+e)
    h=b.hand[e];v,f=box(.054,.056,.0055,.0026,.86,3);b.add(place(v,(w1+h['c'])/2-h['n']*.0175+h['d']*.012,z=-h['n'],y=h['d']),f,'blanc','wrist.'+e)
    for i in range(2,6):p0,p1=J[f'finger{i}-1.{e}'],J[f'finger{i}-2.{e}'];v,f=box(.0125,.024,.0045,.002,.8);b.add(place(v,p0*.6+p1*.4-h['n']*.0098,z=-h['n'],y=p1-p0),f,'blanc',f'finger{i}-1.{e}')
    # brassard du haut
    V,F=b.shell(u0,a1,ob,(-180,180),(.62,.66),off=.0055,n=(26,1),wrap=True,mods=[sol(.003),bev(.001,1)]);b.add(V,F,'rouge_l','upperarm01.'+e)
# ruban rouge au bras droit, côté sans épaulière
a0,a1=J['upperarm01.R'],J['lowerarm01.R'];c=a0*.42+a1*.58
for k in(0,1):pts=crv([c+A([-.04,.02,0]),c+A([-.07,-.04,-.03-k*.02]),c+A([-.08-k*.03,-.17,-.05]),c+A([-.06-k*.05,-.30+k*.07,-.10])],16);V,F=sweep(pts,np.linspace(.007,.016,16),.0010,shape=SQ,up=(-1,0,0),roll=np.linspace(0,1.2-k*2,16));b.add(V,F,'rouge_s','upperarm01.R',1,70)
# ---- jambes : cuissardes sombres, cuissards, jambières, bottes à talon
for s,e in both:
    h,k,a=J['upperleg01.'+e],J['lowerleg01.'+e],J['foot.'+e]
    V,F=b.shell(h,k,(s*.62,0,.8),(-60,60),(lambda u:.44+.05*u*u,lambda u:.83-.06*(1-u*u)),off=lambda u,v:.0058+.0035*np.exp(-(u/.1)**2),n=(24,14),smooth=2,mods=[sol(.0035),bev(.0015,2)]);b.add(V,F,'blanc','upperleg01.'+e);g=b.grid
    for j in(0,-1):V,F=sweep(g[:,j],.0027,n=6,up=(s*.6,0,.8));b.add(V,F,'rouge_l','upperleg01.'+e,1,70)
    for t in(.50,.72):V,F=b.shell(h,k,fw,(-180,180),(t,t+.016),off=.0062,n=(28,1),wrap=True,smooth=1.2,mods=[sol(.002),bev(.0006,1)]);b.add(V,F,'cordon_r','upperleg01.'+e)
    c=k+A([0,.004,0]);V,F=b.shell(c+A([0,.085,0]),c-A([0,.085,0]),fw,(-64,64),(lambda u:.06+.24*u*u,lambda u:.92-.26*u*u),off=lambda u,v:.0095+.010*np.exp(-(u/.5)**2-((v-.5)/.3)**2),n=(18,14),smooth=2,mods=[sol(.004),bev(.002,2)]);b.add(V,F,'blanc','lowerleg01.'+e)
    V,F=sweep(np.r_[b.grid[:,0],b.grid[-1,1:],b.grid[::-1,-1][1:],b.grid[0,::-1][1:]],.0024,n=5,up=fw);b.add(V,F,'or','lowerleg01.'+e,1,70)
    # jambière : longue, à nervures
    V,F=b.shell(k,a,fw,(-104,104),(lambda u:.19+.08*u*u,lambda u:.985-.05*u*u),off=lambda u,v:.0052+.0050*np.exp(-(u/.09)**2)+.0018*(np.cos(u*math.pi*5)>.45),n=(44,18),smooth=1.8,mods=[sol(.0035),bev(.0013,2)]);b.add(V,F,'blanc','lowerleg01.'+e);g=b.grid
    V,F=sweep(g[:,0],.0028,n=6,up=fw);b.add(V,F,'rouge_l','lowerleg01.'+e,1,70)
    for t in(.36,.66,.86):V,F=b.shell(k,a,fw,(-180,180),(t,t+.016),off=.0125,n=(30,1),wrap=True,smooth=1.2,mods=[sol(.002),bev(.0006,1)]);b.add(V,F,'cordon_r','lowerleg01.'+e)
    # escarpin-botte
    fm=(b.W[:,b.idx['foot.'+e]]>.5);fv=b.V[fm];z1=fv[:,2].max();zh=fv[:,2].min();ball_=A([np.median(fv[fv[:,2]>z1-.08][:,0]),.022,z1-.062]);tip=A([ball_[0]-s*.004,.017,z1+.004]);heel=A([a[0],a[1]-.050,a[2]-.030])
    def shoe(P):
        q=smin(S.cap(P,a,(a+ball_)/2+A([0,.010,.0]),.0265,.0255),S.cap(P,(a+ball_)/2+A([0,.006,.0]),ball_+A([0,.010,0]),.0265,.0265),.03);q=smin(q,S.cap(P,ball_+A([0,.008,0]),tip+A([0,-.004,.040]),.0255,.0065),.02);q=smin(q,S.cap(P,heel+A([0,.012,0]),a+A([0,.01,-.004]),.0215,.027),.035);q=smin(q,S.cap(P,a,a+(k-a)*.15,.0245,.0290),.04);return smax(q,.006-P[...,1],.004)
    V,F=sdf(shoe,(ball_[0]-.06,0,zh-.07),(ball_[0]+.06,a[1]+.085,z1+.075),.0052,.5);b.add(V,F,'blanc',lambda P,W,ix,e=e,y=a[1]:(W.__setitem__((slice(None),ix['foot.'+e]),1-ss(y+.0,y+.05,P[:,1])),W.__setitem__((slice(None),ix['lowerleg01.'+e]),ss(y+.0,y+.05,P[:,1]))))
    # semelle rouge et talon
    q=crv([heel+A([0,-.010,-.022]),heel+A([0,-.013,.006]),(heel+ball_)/2+A([0,-.018,.004]),ball_+A([0,-.017,0]),tip+A([0,-.0105,.049])],22);V,F=sweep(q,np.interp(np.linspace(0,1,22),[0,.15,.4,.75,.93,1],[.014,.024,.019,.029,.019,.006]),.0042,shape=SQ,up=(0,1,0));V,F=bl(V,F,[bev(.0015,2)]);V[:,1]=np.maximum(V[:,1],0);b.add(V,F,'rouge_l','foot.'+e)
    hy=heel+A([0,-.008,-.010]);V,F=sweep([hy,hy*A([1,.55,1])+A([0,0,-.006]),A([hy[0],.0,hy[2]-.008])],[.0170,.0085,.0062],[.0165,.0090,.0068],12,up=(0,0,1));b.add(V,F,'rouge_l','foot.'+e,1,50)
# ---- masque de renard à filtres
def fox(P):
    x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);d=S.ell(x,(0,.004,.012),(.082,.100,.088));d=smin(d,S.cap(x,(.040,-.030,.066),(.012,-.062,.112),.030,.016),.03)
    d=smin(d,S.cap(x,(0,.030,.092),(0,-.044,.150),.012,.0095),.026)          # chanfrein
    d=smin(d,S.ell(x,(0,-.034,.098),(.021,.036,.036)),.016)                      # le museau est plein : on ne voit plus au travers
    d=smin(d,S.cap(x,(0,-.056,.100),(0,-.058,.146),.019,.0125),.014)           # museau
    d=smax(d,-S.ell(x,(.090,-.052,.076),(.034,.050,.036)),.018)               # joues creusées
    d=smin(d,S.cap(x,(.018,.042,.094),(.066,.052,.066),.005,.004),.012)         # arcade fine, relevée
    d=smax(d,-S.cap(x,(0,-.0665,.170),(.022,-.0545,.120),.0014,.0014),.0015)   # sourire
    return np.maximum(d,-.012-P[...,2])
MF=sdf(fox,(-.11,-.13,-.02),(.11,.12,.175),.0036,.5);head(MF,'porcelaine',1,60);on=surface_(MF)
# la tête : crâne, mâchoire et menton sous une cagoule ; puis un vrai cou, du col jusque sous l'oreille
def crane(P):
    x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);d=S.ell(x,(0,.022,-.018),(.079,.098,.092))
    d=smin(d,S.cap(x,(.047,-.026,-.004),(.026,-.070,.042),.022,.016),.030);d=smin(d,S.cap(x,(0,-.076,.050),(.012,-.074,.050),.0165,.015),.016)
    d=smin(d,S.ell(x,(0,-.030,.020),(.046,.050,.052)),.022);return smax(d,-S.ell(x,(0,-.118,-.006),(.060,.052,.070)),.014)
CR=sdf(crane,(-.1,-.12,-.13),(.1,.13,.1),.0055,.8);head(CR,'soie')
NB=(J['neck01']-hc-A([0,.006,-.010]))/K;NB=A([0,NB[1]-.030,NB[2]])
def cou(P):
    x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);d=S.cap(x,(0,-.030,-.026),tuple(NB),.0435,.0485)
    d=smin(d,S.cap(x,(.040,-.036,-.030),(.013,NB[1]+.018,NB[2]+.040),.0095,.0085),.012)      # le muscle qui descend de l'oreille
    d=smin(d,S.cap(x,(0,-.080,.012),(0,-.112,.010),.0100,.0090),.016);return d                # la gorge
Vn,Fn=sdf(cou,(-.08,NB[1]-.02,-.11),(.08,.02,.08),.0055,.8)
def wcou(P,W,ix):k=ss(J['neck01'][1]-.01,hc[1]-.085,P[:,1]);W[:,ix['head']]=k+1e-4;W[:,ix['neck01']]=1-k
b.add(H(Vn),Fn,'chair',wcou,1,60)
# le cordon du casque, noué sous le menton
on_c=surface_(CR)
for e_ in(0,.0135):
    q=crv([A([s_*x,y,z]) for s_,x,y,z in((-1,.083,.010,-.012+e_*.4),(-1,.068,-.036,.010+e_),(-1,.038,-.076,.036+e_),(1,.0,-.0955,.050+e_*.6),(1,.038,-.076,.036+e_),(1,.068,-.036,.010+e_),(1,.083,.010,-.012+e_*.4))],40);head(sweep(q,.0034,.0034,8,up=(0,0,1)),'cordon_r',1,70)
v,f=ball(.0072,14,9,(1.25,.9,.9));head((v+A([0,-.0990,.0555]),f),'cordon_r')
for s_ in(1,-1):head(sweep(crv([A([0,-.099,.0560]),A([s_*.011,-.1045,.0600]),A([s_*.019,-.1130,.0590]),A([s_*.020,-.1240,.0560])],14),.0029,.0029,7,up=(0,0,1)),'cordon_r',1,70)
for s in(1,-1):
    q=crv([on(s*x,y,.0008) for x,y in((.0165,-.0010),(.030,.0045),(.046,.0145),(.060,.0255),(.0715,.0360))],18);head(sweep(q,.0042*np.sin(np.linspace(.20,math.pi-.12,18))**.8+.0003,.0016,6,up=(0,0,1)),'lueur',1,80)
    def paint(pts,w,m='rouge_peint',n=18):
        q=crv([(x*s,y,0) for x,y in pts],n);P_=[];
        for x,y,_ in q:P_.append(on(x,y,.0006))
        W=w*np.sin(np.linspace(.12,math.pi-.12,n))**.8;head(sweep(P_,W,.0009,6,up=(0,0,1)),m,1,80)
    paint([(.072,.018),(.062,.004),(.044,-.010)],.0030);paint([(.070,.000),(.056,-.016),(.040,-.026)],.0026);paint([(.015,.0),(.030,.0055),(.050,.0200),(.0725,.040)],.0018);paint([(.008,.060),(.012,.075),(.004,.092)],.0030)
    # filtres de joue
    ax=nz(A([s*.80,-.34,.50]));o2=A([s*.034,-.058,.093]);L=lambda pr,n=24:(place(lathe(pr,n)[0],o2,y=ax),lathe(pr,n)[1])
    head(L([(.0165,0),(.0175,.005),(.0175,.012),(.0215,.0145),(.0215,.031),(.0198,.034),(.0145,.034),(.0135,.031)],28),'blanc',1,32);head(L([(.0137,.0305),(.0137,.0322),(.008,.0335)],20),'noir',1,30);v,f=torus(.0217,.0016,28,6);head((place(v+A([0,.0165,0]),o2,y=ax),f),'rouge_l',1,80);v,f=torus(.0217,.0011,28,5);head((place(v+A([0,.0285,0]),o2,y=ax),f),'or',1,80)
    for i in range(3):v,f=box(.018-abs(i-1)*.005,.0016,.0022,.0004);head((place(v+A([0,.0338,(i-1)*.0058]),o2,y=ax,z=(0,1,0)),f),'or')
v,f=ball(.0078,14,9,(1.15,.8,.9));head((v+A([0,-.0445,.1555]),f),'noir')
paint_=[(0,.052),(0,.070),(0,.094)];q=[on(0,y,.0007) for y in np.linspace(.050,.094,14)];head(sweep(q,.0034*np.sin(np.linspace(.1,3.04,14)),.0009,6,up=(0,0,1)),'rouge_peint',1,80)
# ---- casque (kabuto) : cloche nervurée, visière, couvre-nuque court, oreilles-cimier
def bowl(a,v,e=0):
    s_,c=math.sin(a),math.cos(a);f=v*math.pi/2;r=math.sin(f)**.88;rib=.0022*max(0,math.cos(a*10))**8*min(1,v*2.2);return A([s_*(.101+e+rib)*r,.052+math.cos(f)**.95*(.092+e+rib),c*((.108 if c>0 else .118)+e+rib)*r-.004])
n,m=120,16;V=[];F=[]
for i in range(n):
    for j in range(m+1):V.append(bowl(i/n*2*math.pi,max(1e-3,j/m)))
for i in range(n):
    for j in range(m):k_=(i+1)%n;F.append((i*(m+1)+j,i*(m+1)+j+1,k_*(m+1)+j+1,k_*(m+1)+j))
V,F=weld(V,F,2e-4);head(bl(V,F,[sol(.004,-1)]),'blanc',1,50)
v,f=lathe([(.017,0),(.0175,.003),(.012,.007),(.0125,.010),(.007,.013),(.002,.014)],20);head((v+A([0,.1425,-.004]),f),'or')
q=A([bowl(a,1,.0025) for a in np.linspace(0,2*math.pi,73)]);head(strap(q,.012,.004,nz(q*A([1,0,1]))),'rouge_l')
V=[];F=[] # visière
for i in range(25):
    u=i/24*2-1;a=u*1.05
    for j in range(5):t=j/4;p=bowl(a,1,.003);V.append(p+A([math.sin(a),0,math.cos(a)])*(.030*t*(1-.75*abs(u)**2.5))+A([0,-.012*t+.004*abs(u)*t,0]))
for i in range(24):
    for j in range(4):F.append((i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1))
head(bl(V,F,[sol(.0035),bev(.0012,2)]),'blanc');head(sweep([V[i*5+4] for i in range(25)],.0026,n=6),'or',1,70)
for q_ in range(3): # shikoro
    V=[];F=[]
    for i in range(37):
        u=i/36*2-1;a=math.pi+u*1.95;p=bowl(a,1,.004);d=A([math.sin(a),0,math.cos(a)])
        for j in range(4):t=j/3;V.append(p+d*(.004+.015*q_+.017*t)+A([0,-.004-.017*q_-.021*t,0]))
    for i in range(36):
        for j in range(3):F.append((i*4+j,(i+1)*4+j,(i+1)*4+j+1,i*4+j+1))
    head(bl(V,F,[sol(.003),bev(.001,1)]),'rouge_l' if q_==2 else 'blanc')
    for i in range(2,36,3):
        for dx in(0,):a_=A(V[i*4+1]);c_=A(V[i*4+3]);d=nz(a_*A([1,0,1]));head(sweep([a_+d*.0035,(a_+c_)/2+d*.0042,c_+d*.0035],.0026,.0013,5,up=d),'cordon_r' if q_<2 else 'cordon_b',1,70)
for s in(1,-1):
    # fukigaeshi
    p=bowl(s*1.22,1,.008);v,f=slab([(-.016,-.020),(.018,-.014),(.022,.012),(-.004,.020),(-.018,.010)],.0035,[bev(.0012,2)]);head((place(v,p+A([s*.010,-.008,.012]),z=(s*.72,.05,.70),y=(0,1,0)),f),'blanc');v,f=lathe([(.0065,0),(.0065,.0025),(.003,.004)],14);head((place(v,p+A([s*.0125,-.008,.0145]),y=(s*.72,.05,.70)),f),'or')
for k in range(14): # nervures du casque
    a=(k+.5)/14*2*math.pi;head(sweep([bowl(a,v,.0012) for v in np.linspace(.16,.97,12)],.0017,.0015,5,up=A([math.sin(a),.3,math.cos(a)])),'or' if k in(0,13) else 'blanc',1,70)
# grand croissant d'or, volontairement asymétrique : une corne longue et haute, l'autre plus courte
p=A(bowl(0,.80,.002))+A([0,-.004,.010]);T_=np.linspace(-1,1,71);qa=[]
for t in T_:
    a_=abs(t)
    if t<0:x,y=-.200*math.sin(a_*1.15)/math.sin(1.15),.024+.062*a_**1.8
    else:x,y=.262*math.sin(a_*1.25)/math.sin(1.25),.024+.205*a_**1.75
    qa.append(p+A([x,y-.020*t,-.030*t*t+.004]))
qa=gaussian_filter(A(qa),(1.5,0),mode='nearest');pk=np.where(T_<0,T_/1.0,T_);ep=.0125*(1-np.abs((T_-.06)/np.where(T_<.06,1.06,.94))**2.0).clip(0,1)**.8+.0006;LO=A([[-1,0],[-.45,.8],[.45,.8],[1,0],[.45,-.8],[-.45,-.8]])
head(sweep(qa,ep,np.maximum(.0044*(1-np.abs(T_)**3),.0006),shape=LO,up=(0,0,1)),'or',1,30)
v,f=slab([(-.0060,-.026),(.0060,-.026),(.0055,.022),(-.0055,.022)],.0045,[bev(.0012,1)]);head((v+p+A([0,.0,.0035]),f),'or')
# ---- chevelure : grande masse blanche, mèches fondues, os dédiés
X0=hc+A([0,0,-.07]);chain=[hc+A([0,.0,-.095]),hc+A([0,-.16,-.13]),hc+A([0,-.36,-.155]),hc+A([0,-.56,-.17]),hc+A([0,-.76,-.18]),hc+A([0,-.95,-.18])]
extra=os_armes(b,.026,.03)+robe_os(yb,.62)+[(f'chev{i+1}','head' if i==0 else f'chev{i}',chain[i]) for i in range(5)]
def wh(P,W,ix):
    y=[c[1] for c in chain[:5]]
    for i in range(5):
        hi=1. if i==0 else 1-ss(y[i]-.02,y[i-1]-.02,P[:,1]);lo=ss(y[i+1]-.02,y[i]-.02,P[:,1]) if i<4 else 1.;W[:,ix[f'chev{i+1}']]=np.maximum(hi*lo,1e-4)
def dos(y): # profondeur du dos + marge
    r=b.bvh.ray_cast(Vector((0,y,-.6)),Vector((0,0,1)));return r[0][2] if r[0] and y>yb-.10 else (b.bvh.ray_cast(Vector((0,yb-.10,-.6)),Vector((0,0,1)))[0][2])
YS=np.linspace(hc[1]-.05,.45,40);ZD=gaussian_filter(A([dos(y) for y in YS]),2.5)
ZF=gaussian_filter(A([max((b.bvh.ray_cast(Vector((x,y,.6)),Vector((0,0,-1)))[0] or Vector((0,0,-.05)))[2] for x in(.06,.085,.105))+.044 for y in YS]),2.2)
back=lambda y:np.interp(-y,-YS,ZD)
def ruban(q,w,ep,poids,mat='cheveux',c=1.,sg=0.,up=None):
    q=gaussian_filter(A(q),(1.4,0),mode='nearest');n=len(q);t=np.linspace(0,1,n);W=w*(.5+.5*np.minimum(1,t*4))*(1-t**6)**.9*(1-.5*t)+.0004
    sh=A([[-1,-.15],[-.5,.55],[0,.80],[.5,.55],[1,-.15],[0,-.5]]);V,F=sweep(q,W,W*ep,shape=sh,up=np.tile(A(up if up is not None else (0,0,-1.)),(n,1)),roll=sg*np.sin(t*2.6));b.add(V,F,mat,poids,c,60)
def meche(a,r0,long,w,ep,ph,ecart,ondul,prof,c=1.):
    n=24;t=np.linspace(0,1,n);p0=H(A([math.sin(a)*.090*r0,.024-.03*(1-r0),math.cos(a)*.100*r0-.006]));sx=math.sin(a);q=[]
    for v in t:
        y=p0[1]-long*v**1.02;fan=(.078+.150*v**.85-.045*ss(.6,1,v))*ecart;x=sx*(.085*(1-ss(0,.25,v))+fan*ss(0,.25,v))+.034*math.sin(v*4.2+.3)*v+ondul*math.sin(v*6+ph)*v*.016+.055*v*v
        zt=back(y)-.026-prof*(.35+.65*math.sin(min(1,v*1.7)*1.57))-.075*ss(.35,1,v)+.045*(abs(sx)**2)*(.4+.6*v);z=p0[2]*(1-ss(0,.20,v))+zt*ss(0,.20,v)+ondul*math.cos(v*5+ph*1.7)*.012*v;q.append((x,y,z))
    ruban(q,w,ep,wh,c=c,sg=.55*math.sin(ph),up=(sx*.75,0,-1))
for c_ in range(3): # du dessous (sombre, plein) vers le dessus
    N_=(20,24,24)[c_]
    for i in range(N_):
        u=(i+.5)/N_*2-1;a=math.pi+u*(1.72,1.62,1.45)[c_]+R1.normal()*.03;L_=(.86,.95,1.02)[c_]+.06*math.cos(a-math.pi)+R1.normal()*.05
        meche(a,.90+.05*c_,L_,(.0235,.0195,.0165)[c_]*(.8+.45*R1.rand()),.30,R1.rand()*6,(.92,1.,1.04)[c_],.5+.7*R1.rand(),(.0,.016,.032)[c_],(.74,.88,.98)[c_]+.08*R1.rand())
for i in range(34):a=math.pi+R1.uniform(-1.7,1.7);meche(a,1.,R1.uniform(.6,1.12),R1.uniform(.003,.006),.5,R1.rand()*6,R1.uniform(.95,1.22),R1.uniform(.8,2.),R1.uniform(.03,.05),R1.uniform(.85,1.05))
# mèches de face, longues, posées sur la cuirasse
def wf(y0):
    def w(P,W,ix):k=ss(y0-.24,y0-.10,P[:,1]);W[:,ix['head']]=k+1e-4;W[:,ix['spine01']]=1-k
    return w
for s in(1,-1):
    for i in range(9):
        k_=i/8;p0=H(A([s*(.080+.004*math.sin(i)),.034,.034-.060*k_]));LL=.40+.07*math.sin(i*2.1)-.12*k_;n=22;t=np.linspace(0,1,n);q=[]
        for v in t:
            y=p0[1]-LL*v;x=s*((.088+.004*(i%3))*(1-v)+(.092+.004*(i%4))*v+.014*math.sin(v*3.6+.4));zf=np.interp(-y,-YS,ZF);z=p0[2]*(1-ss(.12,.55,v))+(zf-.020*k_+.004*(i%2))*ss(.12,.55,v);q.append((x,y,z))
        ruban(q,(.0085 if i%3 else .0125),.34,wf(p0[1]),c=.86+.16*R1.rand(),sg=.3*math.sin(i),up=(s*.35,0,1))
# ---- armes : très long katana, C96, fourreau
def courbe(y,L,f):return -f*((y/L)**2)
L_=1.22;ys=np.linspace(0,1,40);V=[];F=[]
for i,t in enumerate(ys):
    y=t*L_;c=courbe(y,L_,.075);w=.0165*(1-.18*t);k_=1-ss(.965,1,t);V+=[(0,y+(.0 if t<1 else .0),c+w*(1 if t<.965 else 1-.0*t)*(k_ if k_>.02 else .02)),(.0034*(1-.25*t),y,c+w*.05*k_),(.0030*(1-.25*t),y,c-w*.78),(0,y,c-w),(-.0030*(1-.25*t),y,c-w*.78),(-.0034*(1-.25*t),y,c+w*.05*k_)]
for i in range(39):
    for j in range(6):F.append((i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j))
F+= [(5,4,3,2,1,0),tuple(39*6+i for i in range(6))];Y0=.105;wr='armeR'
bm=lambda V:main_(b,'R',A(V),.026)
b.add(bm(A(V)+A([0,Y0+.014,0])),F,'lame',wr,1,14)
v,f=box(.0105,.030,.036,.002);b.add(bm(v+A([0,Y0+.024,0])),f,'or',wr)
v,f=lathe([(.034,-.0025),(.036,-.0015),(.036,.0015),(.034,.0025)],40);v=v*A([.92,1,1.06]);b.add(bm(v+A([0,Y0+.004,0])),f,'or',wr);v,f=torus(.0345,.0024,40,6);b.add(bm(v*A([.92,1,1.06])+A([0,Y0+.004,0])),f,'rouge_l',wr,1,80)
hd=np.linspace(-.235,Y0,10);V,F=sweep([(0,y,-.012*((y-Y0)/.34)**2*-1*0) for y in hd],.0115,.0155,14,up=(0,0,1));b.add(bm(V),F,'blanc_s',wr,1,60)
for i in range(13): # tressage croisé
    y=-.215+i*.0235
    for s in(1,-1):
        for sd in(1,-1):q=[(sd*(.0122+.0008*(s>0))*math.cos(a),y+s*.0115*a/1.25,.0160*math.sin(a)) for a in np.linspace(-1.25,1.25,7)];V,F=sweep(q,.0034,.0010,5,up=(sd,0,0));b.add(bm(V),F,'cordon_r',wr,1,70)
v,f=lathe([(.010,-.250),(.0125,-.248),(.0125,-.230),(.0118,-.226)],16,1,1.32);b.add(bm(v),f,'or',wr)
q=crv([(0,-.246,.010),(.012,-.268,.026),(.018,-.235,.040),(.012,-.150,.046)],20);V,F=sweep(q,.0025,n=6);b.add(bm(V),F,'cordon_r',wr,1,70);v,f=lathe([(.004,.0),(.0065,.01),(.0085,.070),(.001,.075)],10);b.add(bm(v+q[-1]),f,'cordon_r',wr)
c96(b,'L')
p,n=at(98);ax=nz(A([-.10,-.42,-1.]));sd=n;y0=p+n*.030+A([0,-.015,.12]);q=[y0+ax*(t*1.24)+A([0,-.055*(t**2)*-1-.02,0]) for t in np.linspace(0,1,28)];V,F=sweep(q,np.r_[.0125,np.full(26,.0118),.0085],np.r_[.0215,np.full(26,.0205),.013],14,up=n);b.add(V,F,'blanc','root',1,50)
for t,m_ in((.0,'or'),(.10,'cordon_r'),(.16,'cordon_r'),(.965,'or')):i=t*27;j=int(i);c=A(q[j])+(A(q[min(27,j+1)])-A(q[j]))*(i-j);v,f=lathe([(.0132,-.010),(.0140,-.008),(.0140,.008),(.0132,.010)],16,1,1.62);b.add(place(v,c,y=ax,x=n),f,m_,'root')
p,n=at(80);ax=nz(A([-.05,-.40,-1.]));y1=p+n*.034+A([0,.030,.085]);mw=lambda V:place(np.asarray(V),y1,y=ax,x=n)
WL=.60;q=[(0,t*(WL+.02),.055*t*t) for t in np.linspace(0,1,16)];V,F=sweep(q,np.r_[np.full(15,.0112),.008],np.r_[np.full(15,.0185),.012],12,up=(1,0,0));V=V[:,[0,1,2]];b.add(mw(V),F,'rouge_l','root',1,50)
for y,m_ in((.012,'or'),(.10,'cordon_b'),(.15,'cordon_b'),(WL+.010,'or')):v,f=lathe([(.0125,-.008),(.0132,-.006),(.0132,.006),(.0125,.008)],14,1,1.58);b.add(mw(v+A([0,y,.055*(y/(WL+.02))**2])),f,m_,'root')
v,f=lathe([(.028,-.002),(.0295,0),(.028,.002)],32);b.add(mw(v+A([0,-.004,0])),f,'or','dosA');v,f=lathe([(.0105,-.195),(.0118,-.19),(.0108,-.10),(.0112,-.008)],12,1,1.35);b.add(mw(v),f,'blanc_s','dosA',1,60);v,f=lathe([(.0115,-.204),(.0125,-.200),(.0125,-.186),(.0115,-.183)],12,1,1.35);b.add(mw(v),f,'or','dosA')
for i in range(8):
    for s in(1,-1):
        for sd in(1,-1):V,F=sweep([(sd*(.0118+.0007*(s>0))*math.cos(a),-.172+i*.0215+s*.0105*a/1.25,.0152*math.sin(a)) for a in np.linspace(-1.25,1.25,6)],.0032,.0010,4,up=(sd,0,0));b.add(mw(V),F,'cordon_r','dosA',1,70)
# la lame du second sabre, au fourreau : elle en sort quand la main gauche la tire
ys=np.linspace(0,1,24);V=[];F=[]
for t in ys:
    y=t*WL;c=.055*t*t;w=.0150*(1-.20*t);k_=1-ss(.95,1,t);V+=[(0,y,c-w*(1 if t<.95 else 1)*max(k_,.02)),(.0032*(1-.25*t),y,c-w*.05*k_),(.0028*(1-.25*t),y,c+w*.72),(0,y,c+w*.92),(-.0028*(1-.25*t),y,c+w*.72),(-.0032*(1-.25*t),y,c-w*.05*k_)]
for i in range(23):
    for j in range(6):F.append((i*6+j,(i+1)*6+j,(i+1)*6+(j+1)%6,i*6+(j+1)%6))
F+=[tuple(range(6)),tuple(23*6+i for i in range(5,-1,-1))];b.add(mw(A(V)+A([0,.004,0])),F,'lame','dosA',1,14)
mv=lambda *v:mw(A([v]))[0];DOS=dict(waki=dict(os='dosA',par='root',lame=1,main=mv(0,-.10,0).tolist(),canon=nz(mv(0,1,0)-mv(0,0,0)).tolist(),haut=nz(mv(0,0,-1)-mv(0,0,0)).tolist(),garde=mv(0,.03,0).tolist(),bouche=mv(0,WL,.055).tolist()))
# sacoches à chargeurs modernes : ceinture et flanc de la cuirasse
bc=lambda a:(lambda p,n:(p+n*.020+A([0,-.010-.016*(1+math.cos(math.radians(a+62)))/2,0]),n))(*at(a))
Q=[bc(a) for a in np.linspace(0,360,61)];V,F=strap([x[0] for x in Q],.026,.0045,A([x[1] for x in Q]));b.add(V,F,'cuir_n','root');p,n=bc(0);v,f=box(.034,.030,.008,.003);b.add(place(v,p+n*.004,y=(0,1,0),z=n),f,'acier_s','root')
def sac_(p,n,w,h,d,bone,mag=1,up=(0,1,0)):
    M=lambda P:place(np.asarray(P),p,y=up,z=n)
    v,f=box(w,h,d,.005,.97,2);b.add(M(v+A([0,0,d/2])),f,'toile_n',bone)
    if mag:
        for (v,f),m_ in chargeur(h*1.45,w*.62,d*.72,.22):b.add(M(v+A([0,h*.30,d*.5])),f,m_,bone,1,40)
        v,f=box(w*.30,h*1.05,.003,.0008);b.add(M(rot(v,(1,0,0),0)+A([0,h*.10,d*1.02])),f,'sangle_r',bone);v,f=box(w*1.04,h*.16,d*1.06,.002);b.add(M(v+A([0,h*.30,d/2])),f,'sangle_r',bone)
    else:v,f=box(w*1.05,h*.42,d*1.08,.004,1,2);b.add(M(v+A([0,h*.31,d/2])),f,'toile_n',bone);v,f=box(w*.22,h*.5,.004,.001);b.add(M(v+A([0,h*.10,d*1.07])),f,'sangle_r',bone);v,f=lathe([(.0045,0),(.0045,.002),(.0025,.0035)],8);b.add(M(rot(v,(1,0,0),90)+A([0,h*.10,d*1.09])),f,'acier_s',bone)
for a,w,h,d,mg in((-30,.050,.082,.030,1),(-50,.050,.082,.030,1),(-76,.062,.075,.036,0),(34,.050,.082,.030,1),(150,.066,.078,.036,0),(-150,.066,.078,.036,0)):p,n=bc(a);sac_(p+n*.004+A([0,-.020,0]),n,w,h,d,'root',mg)
for a,t in((-19,.232),(-42,.236),(-65,.242)):p,n=PF(a,t),NF(a,t);sac_(p+n*.009,n,.040,.066,.024,wT,1)
for t in(.205,.262):q=[PF(a,t)+NF(a,t)*.0095 for a in np.linspace(-84,-4,14)];V,F=strap(q,.012,.003,A([NF(a,t) for a in np.linspace(-84,-4,14)]));b.add(V,F,'cuir_n',wT)
M_=dict(chair=dict(c='#cf9b82',r=.65,ao=0,gros=9),laque_n=dict(c='#15151a',r=.4,k='laque',ds=True),pompon=dict(c='#d09a48',r=.8,k='soie'),toile_n=dict(c='#24252b',r=.9,k='tissu'),sangle_r=dict(c='#8f1520',r=.8,k='tissu'),acier_s=dict(c='#6b7078',r=.35,m=.9,k='metal'),cuir_n=dict(c='#26181a',r=.55,k='cuir'),laiton=dict(c='#b98a3c',r=.35,m=.9,k='metal'),cuivre=dict(c='#a4552c',r=.4,m=.9,k='metal'),soie=dict(c='#1a1b21',r=.6,k='soie'),blanc=dict(c='#e8e5de',r=.26,k='laque'),porcelaine=dict(c='#f1eee8',r=.22,k='laque',gros=9),rouge_l=dict(c='#a80f1b',r=.24,k='laque'),rouge_s=dict(c='#a5101c',r=.72,k='soie',ds=True),blanc_s=dict(c='#e6e2da',r=.8,k='soie',ds=True),cordon_r=dict(c='#b3121e',r=.75,k='soie',ds=True),cordon_b=dict(c='#ece8df',r=.75,k='poil'),or_=0,noir=dict(c='#121316',r=.35),lueur=dict(c='#3a0402',r=.08,e=[1,.03,.015],ao=0),rouge_peint=dict(c='#ae1420',r=.35),cheveux=dict(c='#fbfafc',r=.46,k='poil',ds=True,aok=.42),
 arme_noir=dict(c='#141619',r=.42,m=.5,k='metal'),arme_acier=dict(c='#454b53',r=.32,m=.9,k='metal'),noyer=dict(c='#5a3019',r=.45,k='bois'),lame=dict(c='#c9ced6',r=.14,m=.95))
del M_['or_'];M_['or']=dict(c='#b98b3c',r=.28,m=.95)
g=[[12,28,20],[58,76,50]];pose=dict(y=-.022,x=.0,rot=dict(root=[0,-6,4.5],spine05=[0,3,-4],spine03=[-4,4,-4],spine01=[-3,5,-2.5],neck01=[2,0,3],head=[4,7,2]),aim={'clavicle_L':['upperarm01_L',[1,.02,-.04]],'upperarm01_L':['lowerarm01_L',[.36,-1,-.12]],'lowerarm01_L':['wrist_L',[.08,-.88,.48]],'upperarm01_R':['lowerarm01_R',[-.44,-1,-.08]],'lowerarm01_R':['wrist_R',[-.24,-.95,.20]]},pieds=dict(L=dict(x=.035,z=.185,yaw=6,genou=[.10,0,1]),R=dict(x=-.075,z=-.13,yaw=-14,genou=[-.02,0,1])),main=dict(R=dict(d=[.16,-.80,-.56],up=[-.44,-.58,.70],poing=[g[1],g[1]]),L=dict(d=[.02,-.74,.67],up=[.1,.67,.74],poing=g)))
if __name__=='__main__':b.export('out/kitsune.glb',M_,extra+[('dosA','root',A(DOS['waki']['main']))],meta=dict(pose=pose,pts=dict(dos=DOS,lame=['armeR',bm([[0,Y0+.03,0]])[0].tolist(),bm([[0,Y0+L_,-.075]])[0].tolist()],canon=bouche(b))))
