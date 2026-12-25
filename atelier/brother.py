from kit import *
from corps import *
b=homme(.75,.2,ech=.965,jambes=1.085);J=b.J;hc=b.hc;K=1.14
H=lambda P:np.asarray(P)*K+hc+A([0,.004,-.012])     # repère tête de Low Ruins -> monde
MO=A([0,0,0.])
def head(VF,mat,c=1.,cr=38):b.add(H(np.asarray(VF[0])+MO),VF[1],mat,'head',c,cr)
both=((1,'L'),(-1,'R'))
# ---- tenue : tissu lourd, plis aux articulations
l=b.lk;torso=(l['head']<.5)&(l['finger']<.3)&(l['wrist']<.6)&(l['foot']<.5)
V,F=b.region(torso,lambda V:.011+.010*ss(J['foot.L'][1]+.16,J['foot.L'][1]+.30,V[:,1])*(1-ss(J['lowerleg01.L'][1]-.10,J['lowerleg01.L'][1]+.02,V[:,1])),[sub(1)],plis(b,1.35));V,F=bl(V,F,[dec(.62)]);b.add(V,F,'drap')
# gants
V,F=b.region((l['finger']+l['wrist'])>.35,.0028,[sub(1)],lambda V:.0012*noise(V,60));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'cuir')
# ---- axe du torse
fw=(0,0,1);yn=J['neck01'][1];yS=J['spine01'][1]
def ray(x,y,d=1):h=b.bvh.ray_cast(Vector((x,y,.6*d)),Vector((0,0,-d)));return h[0][2] if h[0] else 0.
def ring(y,off,h,t,mat,bone,n=48):return anneau(b,y,off,h,t,mat,bone,n,.03)
yb=J['root'][1]+.055;at=ring(yb,.020,.055,.008,'cuir','root')
p,n=at(0);v,f=box(.066,.06,.012,.004);b.add(v+p+A([0,0,.004]),f,'acier','root');v,f=box(.046,.04,.016,.003);b.add(v+p+A([0,0,.005]),f,'plaque','root')
# ---- gilet pare-balles : panneaux rigides et plats, qui ne suivent pas le corps
zf=max(ray(x,y) for x in(0,.06,.1,-.06) for y in(yS-.05,yS,yS+.05))+.018;zb=min(ray(x,y,-1) for x in(0,.08,-.08) for y in(yS-.05,yS+.05))-.016
RG=.34;yV=yS-.035;H_=.40
def gil(V,s=1.):return cintre(V,RG,(0,yV,zf if s>0 else zb),s,-2. if s>0 else 2.)
def taille(v):v=np.array(v);k=1-.34*ss(.085,.19,v[:,1])-.05*ss(-.10,-.2,v[:,1]);v[:,0]*=k;return v
for s_ in(1,-1):
    v,f=gbox(.335,H_,.040,12,8,.010);b.add(gil(taille(v),s_),f,'poche','spine01');v,f=gbox(.300,H_-.05,.012,10,8,.004);b.add(gil(taille(v)+A([0,0,.024]),s_),f,'gilet','spine01')
# sangles MOLLE
for i in range(8):
    y=-.165+i*.040;w=.285*(1-.34*float(ss(.085,.19,y)));v,f=gbox(w,.021,.004,10,1,.0008);b.add(gil(v+A([0,y,.032])),f,'sangle','spine01')
    for k in range(9):
        v,f=box(.0035,.023,.0045,0);b.add(gil(v+A([(k-4)*w/9,y,.0335])),f,'arme_noir','spine01')
# ceinture ventrale rigide, épaules rembourrées
ring(yV-.035,.026,.175,.016,'poche','spine03');ring(yV+.02,.043,.022,.004,'sangle','spine03');ring(yV-.075,.043,.022,.004,'sangle','spine03')
for s_,e in both:
    q=[(s_*.098,yV+H_/2-.045,zf+.010),(s_*.108,yn-.030,.085),(s_*.112,yn+.006,.015),(s_*.108,yn-.030,-.065),(s_*.098,yV+H_/2-.045,zb-.010)];q=crv(q,20);N_=[nz(A([0,1.,0])*math.sin(t)+A([0,0,1])*math.cos(t)) for t in np.linspace(.2,math.pi-.2,20)];V,F=strap(q,.068,.022,A(N_),.006);b.add(V,F,'poche','spine01');V,F=strap(q[2:-2]+A(N_)[2:-2]*.012,.036,.005,A(N_)[2:-2]);b.add(V,F,'sangle','spine01');v,f=box(.050,.026,.012,.003);b.add(place(v,q[3]+A(N_[3])*.014,y=q[2]-q[4],z=N_[3]),f,'acier','spine01')
def G(L,x,y,z,bone='spine01',rz=0,cr=40,pre=None):
    for (v,f),m in L:b.add(gil(rot(np.asarray(v),(0,0,1),rz)+A([x,y,z])),f,m,bone,1,cr)
def pouch_(w,h,d,m='poche'):
    o=[(box(w,h,d,.006,.97,3),m)];v,f=box(w*1.05,h*.34,d*1.08,.005,1,3);o.append(((v+A([0,h*.34,0]),f),m));v,f=box(w*.26,h*.5,.004,.001);o.append(((v+A([0,h*.06,d*.55]),f),'sangle'));v,f=lathe([(.0055,0),(.0055,.002),(.003,.004)],8);o.append(((rot(v,(1,0,0),90)+A([0,h*.10,d*.56]),f),'acier'));return o
# trois porte-chargeurs ouverts : les chargeurs dépassent
for i,x in enumerate((-.098,0,.098)):
    G([(box(.082,.115,.046,.006,.98,3),'poche'),((box(.086,.018,.050,.003)[0]+A([0,.030,0]),box(.086,.018,.050,.003)[1]),'sangle')],x,-.118,.058,'spine03')
    for k in(-1,1):G(chargeur(.165,.026,.040,.30),x+k*.020,-.070,.058,'spine03',0)
# couteaux de poitrine, tête en bas ; boîtier filtrant ; radio
G([((v*A([1,-1,1]),[q[::-1] for q in f]),m) for (v,f),m in couteau(.145,.028)],.092,.045,.044,'spine01',14);G([((v*A([1,-1,1]),[q[::-1] for q in f]),m) for (v,f),m in couteau(.120,.024)],.052,.050,.044,'spine01',9)
bz=.062;G([(box(.092,.080,.044,.009,1,3),'plaque')]+[((box(.066,.006,.047,.002)[0]+A([0,-.020+i*.014,0]),box(.066,.006,.047,.002)[1]),'arme_noir') for i in range(3)]+[((lathe([(.026,0),(.028,.004),(.028,.02),(.023,.024)],20)[0]+A([0,.036,0]),lathe([(.026,0),(.028,.004),(.028,.02),(.023,.024)],20)[1]),'acier')],-.030,.075,bz)
bx=gil(A([[-.030,.075,bz]]))[0]
G([(box(.048,.098,.030,.006,.96,2),'arme_noir')]+[((box(.030,.0035,.004,.0008)[0]+A([0,.012+i*.008,.016]),box(.030,.0035,.004,.0008)[1]),'acier') for i in range(4)]+[((lathe([(.0055,0),(.0055,.02),(.0028,.024),(.0022,.24),(.004,.242),(.004,.252)],8)[0]+A([.012,.048,0]),lathe([(1,0)]*6,8)[1]),'gomme')],-.108,.075,.050)
# ---- ceinturon chargé
def B_(L,a,dy,dz=0.,rz=0,bone='root',inv=0):
    p,n=at(a)
    for (v,f),m in L:b.add(place(rot(np.asarray(v),(0,0,1),rz),p+n*(.012+dz)+A([0,dy,0]),y=(0,1,0),z=n),f,m,bone,1,40)
for a in(36,58,-36):B_(pouch_(.060,.088,.036,'cuir'),a,-.018,.008)
for a in(-60,-74):B_([(box(.044,.080,.034,.005,1,2),'poche')],a,-.030,.006);B_(chargeur(.15,.024,.040,.3),a,.012,.008)
for a in(150,-150,180):B_(pouch_(.080,.095,.040),a,-.022,.008)
B_(couteau(.155,.030),104,-.03,.010,-6)
# étui-crosse en noyer du C96, à droite
p,n=at(-100);pr=[(.004,-.25),(.016,-.24),(.022,-.18),(.026,-.08),(.030,.0),(.031,.045),(.027,.055)];v,f=lathe(pr,14,.72,1.25);b.add(rot(rot(v,(1,0,0),-8),(0,0,1),-5)+p+A([-.03,-.075,0]),f,'noyer','root',1,50)
for y in(-.02,-.15):v,f=lathe([(.0305,-.009),(.0315,-.007),(.0315,.007),(.0305,.009)],14,.78 if y>-.1 else .66,1.28 if y>-.1 else 1.05);b.add(rot(rot(v+A([0,y,0]),(1,0,0),-8),(0,0,1),-5)+p+A([-.03,-.075,0]),f,'cuir','root')
# ---- dos : sangles MOLLE, râtelier et armes croisées
for k_ in range(8):
    y=-.165+k_*.040;w=.285*(1-.34*float(ss(.085,.19,y)));v,f=gbox(w,.021,.004,10,1,.0008);b.add(gil(v+A([0,y,.032]),-1),f,'sangle','spine01')
    for q_ in range(9):v,f=box(.0035,.023,.0045,0);b.add(gil(v+A([(q_-4)*w/9,y,.0335]),-1),f,'arme_noir','spine01')
yD=yV+.035;zD=zb-.040
v,f=gbox(.150,.150,.022,4,4,.006);b.add(gil(v+A([0,.035,.045]),-1),f,'plaque','spine01')
for x in(-.055,.055):
    for y in(-.055,.055):v,f=lathe([(.0065,0),(.0065,.004),(.0035,.007)],8);b.add(place(v,A([x,yD+y,zD-.028]),y=(0,0,-1)),f,'acier','spine01')
DOS={}
for fic,s_,dz,cz_,ec,ang in(('pompe',-1,-.034,.085,.95,36),('stg44',1,-.078,.075,.96,36)):
    ax=A([s_*math.sin(math.radians(ang)),math.cos(math.radians(ang)),0]);o=A([0,yD+.015,zD+dz]);nx=A([0,0,-1.])
    os_={'pompe':'dosA','stg44':'dosB'}[fic];pose_=lambda P,o=o,ax=ax,cz_=cz_,s_=s_:place(np.asarray(P)+A([0,-.02,cz_]),o,x=nx*s_,z=-ax)
    arme(b,fic,pose_,os_,ec,.34)
    # repères de l'arme : poignée, garde-main, bouche, dessus
    q_=lambda *v:pose_(A([v])*ec)[0].tolist();PR={'stg44':((0,-.012,.028),(0,.030,-.235),(0,.063,-.482)),'pompe':((0,.012,.095),(0,.022,-.265),(0,.055,-.565))}[fic];DOS[fic]=dict(os=os_,main=q_(*PR[0]),avant=q_(*PR[1]),bouche=q_(*PR[2]),haut=(A(q_(0,1,0))-A(q_(0,0,0))).tolist(),canon=(A(q_(0,0,-1))-A(q_(0,0,0))).tolist())
    for d_ in(-.125,.105): # colliers de cuir à boucle
        c=o+ax*d_;V,F=torus(1,.12,18,6);V=A(V)*A([.030,.052,.050]);b.add(place(V,c+nx*0,y=ax,x=nx),F,'cuir','col'+os_[-1]);v,f=box(.030,.024,.010,.002);b.add(place(v,c+nx*.033,y=ax,z=nx),f,'acier','col'+os_[-1])
# grenades à manche au ceinturon
for a in(128,-128):
    L_=[(lathe([(.010,-.13),(.0125,-.125),(.0110,-.02),(.0115,.03),(.030,.034),(.031,.040),(.031,.110),(.028,.115),(.004,.116)],12),'arme_noir'),(lathe([(.0135,-.085),(.0150,-.082),(.0150,-.060),(.0135,-.057)],12),'sangle')];B_([((A(v)*A([1,-1,1]),[q[::-1] for q in f]),m) for (v,f),m in L_],a,-.02,.030,8 if a>0 else -8)
# ---- épaulières à deux lames
for s,e in both:
    a0,a1=J['upperarm01.'+e],J['lowerarm01.'+e];d=nz(a1-a0);o=nz(A([s,.75,0])-d*(A([s,.75,0])@d))
    dome=lambda u,v:.034+.028*np.sin(np.pi*np.clip(v*.62+.12,0,1))-.012*np.abs(u)**3
    V,F=b.shell(a0-d*.05,a1,o,(-98,98),(lambda u:.02+.05*u*u,lambda u:.50-.14*abs(u)**2.5),off=dome,n=(28,14),smooth=2.5,mods=[sol(.007),bev(.003,3)]);g1=b.grid;b.add(V,F,'plaque','upperarm01.'+e)
    V,F=b.shell(a0-d*.05,a1,o,(-90,90),(lambda u:.40-.06*u*u,lambda u:.70-.12*abs(u)**2.5),off=lambda u,v:.030+.006*v,n=(24,8),smooth=2,mods=[sol(.006),bev(.0025,2)]);b.add(V,F,'plaque','upperarm01.'+e)
    q=g1[2:-2,-2]+o*.0085;q=g1[1:-1,-1];V,F=sweep(q,.0048,n=6,up=o);b.add(V,F,'acier','upperarm01.'+e,1,60)
    rivets(b,[g1[i,2]+nz(g1[i,2]-(a0+d*((g1[i,2]-a0)@d)))*.0075 for i in(6,14,22)],[nz(g1[i,2]-(a0+d*((g1[i,2]-a0)@d))) for i in(6,14,22)],.0055,'acier','upperarm01.'+e)
    if s<0: # l'oeil fêlé, peint sur l'épaule droite
        def on(x,y):
            i=14+x*8.5;j=6.6+y*3.6;i0,j0=int(i),int(j);fi,fj=i-i0,j-j0;p=(g1[i0,j0]*(1-fi)+g1[i0+1,j0]*fi)*(1-fj)+(g1[i0,j0+1]*(1-fi)+g1[i0+1,j0+1]*fi)*fj;n=nz(p-(a0+d*((p-a0)@d)));return p+n*.0062
        X=np.linspace(-1,1,17)
        for sg in(1,-1):V,F=sweep([on(x*.95,sg*(1-x*x)*.62) for x in X],.0022,.0016,5,up=o);b.add(V,F,'peinture','upperarm01.'+e,1,70)
        V,F=sweep([on(.33*math.cos(t),.36*math.sin(t)) for t in np.linspace(0,6.283,20)],.0035,.0018,5,up=o);b.add(V,F,'rouge_peint','upperarm01.'+e,1,70)
        V,F=sweep([on(*q) for q in((.25,.98),(.05,.5),(.12,.1),(-.12,-.35),(-.05,-.95))],.0016,.002,4,up=o);b.add(V,F,'peinture','upperarm01.'+e,1,70)
    # coudière, brassard d'avant-bras
    w1=J['wrist.'+e];f_=nz(w1-a1);back=nz(-(f_-d*(f_@d)));ob=nz(back-f_*(back@f_))
    v,f=ball(1,16,10,(.044,.052,.030));b.add(place(v,a1+back*.034,z=back,y=-d),f,'plaque','lowerarm01.'+e);
    V,F=b.shell(a1,w1,ob,(-78,78),(lambda u:.16+.10*u*u,lambda u:.90-.05*u*u),off=lambda u,v:.017+.006*np.exp(-(u/.12)**2),n=(20,12),smooth=1.6,mods=[sol(.006),bev(.0025,2)]);b.add(V,F,'plaque','lowerarm01.'+e)
    for t in(.30,.74):
        V,F=b.shell(a1,w1,ob,(-180,180),(t,t+.075),off=.0215,n=(28,1),wrap=True,smooth=1,mods=[sol(.003),bev(.0008,1)]);b.add(V,F,'sangle','lowerarm01.'+e)
    # plaque de main et phalanges
    h=b.hand[e];v,f=box(.066,.058,.007,.003,.92);b.add(place(v,(w1+h['c'])/2-h['n']*.024+h['d']*.012,z=-h['n'],y=h['d']),f,'plaque','wrist.'+e)
    for i in range(2,6):
        p0,p1=J[f'finger{i}-1.{e}'],J[f'finger{i}-2.{e}'];v,f=box(.017,.028,.006,.0025,.9);b.add(place(v,p0*.62+p1*.38-h['n']*.0125,z=-h['n'],y=p1-p0),f,'plaque',f'finger{i}-1.{e}')
# ---- jambes : sangles, cuissards légers, genouillères, jambières, bottes
for s,e in both:
    h,k,a=J['upperleg01.'+e],J['lowerleg01.'+e],J['foot.'+e]
    for t in(.30,.52):V,F=b.shell(h,k,fw,(-180,180),(t,t+.055),off=.0215,n=(28,1),wrap=True,smooth=1.5,mods=[sol(.0035),bev(.0008,1)]);b.add(V,F,'sangle','upperleg01.'+e)
    d_=nz(k-h);o_=nz(A([s*.86,0,.5])-d_*(A([s*.86,0,.5])@d_));c0=h+(k-h)*.44;rr=b.bvh.ray_cast(Vector(c0),Vector(o_))[3]+.026;Mh=lambda v,c0=c0,o_=o_,rr=rr,d_=d_:place(v,c0+o_*rr,y=-d_,z=o_)
    v,f=gbox(.105,.175,.012,5,1,.004);v=np.asarray(v);v[:,2]-=v[:,0]**2*5.5;b.add(Mh(v),f,'plaque','upperleg01.'+e)
    if s>0:
        for x in(-.026,.026):
            v,f=box(.044,.095,.036,.005,1,2);b.add(Mh(v+A([x,-.030,.024])),f,'poche','upperleg01.'+e)
            for (v,f),m in chargeur(.16,.024,.044,.3):b.add(Mh(rot(v,(0,1,0),90)*A([.62,1,1])+A([x,.008,.024])),f,m,'upperleg01.'+e)
    else:
        for (v,f),m in couteau(.19,.034):b.add(Mh(v+A([0,.040,.014])),f,m,'upperleg01.'+e)
    c=k+A([0,-.005,0]);V,F=b.shell(c+A([0,.1,0]),c-A([0,.1,0]),fw,(-66,66),(lambda u:.10+.18*u*u,lambda u:.90-.18*u*u),off=lambda u,v:.026+.02*np.exp(-(u/.6)**2-((v-.5)/.33)**2),n=(18,12),smooth=2,mods=[sol(.007),bev(.003,3)]);b.add(V,F,'plaque','lowerleg01.'+e)
    V,F=b.shell(k,a,fw,(-72,72),(lambda u:.20+.05*u*u,lambda u:.70-.05*u*u),off=lambda u,v:.021+.010*np.exp(-(u/.13)**2),n=(22,14),smooth=2,mods=[sol(.006),bev(.0025,2)]);b.add(V,F,'plaque','lowerleg01.'+e)
    fm=(b.W[:,b.idx['foot.'+e]]>.4);fv=b.V[fm];cx=(fv[:,0].min()+fv[:,0].max())/2;z0_,z1=fv[:,2].min(),fv[:,2].max();BV=bottine(b,e,a,k,None,cx,z0_-.004,z1+.004,'cuir','gomme',haut=.40);on_=surface_(BV)
    for i in range(8):
        y=.082+i*.026;pt=[]
        for x in(-.020,0,.020):
            xx=(cx if y<.13 else a[0])+x;h_=on_(xx,y+x*.18,.0015);pt.append(h_)
        V,F=sweep(crv(pt,5),.0030,n=4);b.add(V,F,'sangle','foot.'+e if y<a[1] else 'lowerleg01.'+e,1,70)
    V,F=b.shell(k,a,fw,(-180,180),(.60,.655),off=.0215,n=(26,1),wrap=True,smooth=1.2,mods=[sol(.004),bev(.001,1)]);b.add(V,F,'sangle','lowerleg01.'+e)
# ---- pans de capote déchirés : côtés et dos
def coat():
    n,m=60,18;rs=np.random.RandomState(3);an=np.linspace(48,312,n+1);tear=gaussian_filter(rs.rand(n+1),.8)*.17+.10*np.abs(np.sin(np.linspace(0,19,n+1)));V=[];F=[]
    for i,a in enumerate(an):
        p,d=at(a);L=.78-tear[i]-.10*math.exp(-((a-180)/40)**2)*0;e=min(i,n-i)/n
        for j in range(m+1):
            t=j/m;y=t*L;w=math.sin(i*.72+1.5*math.sin(t*3))*.022*t**.8+math.sin(i*1.9+t*2)*.007*t;fl=.012+.16*t**1.15+w;q=p+d*(fl-.006)+A([0,-.018-y,0]);q=q+A([0,0,-.05*t*t]);V.append(q)
    for i in range(n):
        for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
    return bl(V,F,[sol(.0035)])
wcoat=jupe(b,yb,.62,.62,.05,cz=.03)
V,F=coat();b.add(V,F,'capote',wcoat,1,75)
# lambeau rouge noué au ceinturon, à gauche
p,n=at(82)
for k,(dx,L) in enumerate(((0,.42),(.022,.30))):
    pts=crv([p+n*.018+A([0,.0,dx]),p+n*.05+A([0,-.06,dx*1.3]),p+n*.062+A([0,-L*.5,-.02-dx]),p+n*.09+A([0,-L,-.05+dx*2])],18);V,F=sweep(pts,np.linspace(.013,.034,18)*(1-.75*ss(.9,1,np.linspace(0,1,18))),.0014,shape=SQ,up=(0,0,1),roll=np.linspace(1.3,1.9-k*1.0,18));b.add(V,F,'rouge',wcoat,1,70)
v,f=ball(.017,10,7,(1,1.2,1));b.add(v+p+n*.016,f,'rouge','root')
# ---- haut col de capote, ouvert devant, pattes rouges
nk=J['neck01']
def collar():
    n,m=44,9;V=[];F=[]
    for i in range(n+1):
        a=math.radians(38+(322-38)*i/n);f=abs(math.cos(a/1.0));e=min(i,n-i)/n
        for j in range(m+1):
            t=j/m;r=.098+.034*t+.018*t*t;V.append(A([math.sin(a)*r*1.10,nk[1]-.035+t*(.128+.02*math.cos(a+math.pi))*(1 if e>.03 else .82),nk[2]+.018+math.cos(a)*r*1.02]))
    for i in range(n):
        for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
    return bl(V,F,[sol(.006),bev(.002,2,50)])
V,F=collar();b.add(V,F,'capote',lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),1)),1,60)
for s,e in both:
    v,f=slab([(-.017,-.03),(.017,-.03),(.017,.03),(-.017,.03)],.003);b.add(place(v,A([s*.079,nk[1]+.018,nk[2]+.114]),y=(s*.16,1,.18),z=(s*.72,-.1,.72)),f,'rouge','spine01');v,f=box(.005,.044,.003,.001);b.add(place(v,A([s*.081,nk[1]+.018,nk[2]+.116]),y=(s*.16,1,.18),z=(s*.72,-.1,.72)),f,'laiton','spine01')
# ---- tête : cagoule, masque, optiques, casque
head(sdf(lambda P:smin(S.ell(P,(0,.02,-.018),(.086,.108,.1)),S.ell(P,(0,-.085,-.005),(.066,.06,.07)),.05)+.0016*np.sin(P[...,1]*150+noise(P,30)*3),(-.11,-.17,-.14),(.11,.15,.11),.008,.6),'drap')
MO=A([0,.0205,.002])
def facies(P):
    Q=np.abs(P*A([1,1,1]));x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1)
    d=S.ell(x,(0,-.016,.02),(.090,.110,.085));d=smin(d,S.ell(x,(0,-.072,.074),(.045,.045,.045)),.03);d=smin(d,S.cap(x,(0,.045,.098),(0,-.05,.113),.008,.014),.018)
    d=smin(d,S.cap(x,(.022,.036,.100),(.075,.052,.07),.010,.008),.012)             # arcade
    d=smax(d,-S.cap(x,(.078,-.04,.074),(.050,-.108,.066),.006,.010),.016)           # creux des joues
    d=smin(d,S.cap(x,(.060,-.030,.085),(.030,-.070,.105),.0045,.006),.008)          # nervure
    d=smax(d,-S.ell(x,(.0385,.006,.112),(.034,.032,.019)),.006)                      # orbites
    return np.maximum(d,-.03-P[...,2])
head(sdf(facies,(-.11,-.145,-.04),(.11,.12,.145),.0042,.45),'gomme')
for s in(1,-1):
    ax=nz(A([s*.27,-.03,.96]));o=A([s*.0385,.0065,.0925]);M=lambda VF:(place(VF[0],o,y=ax),VF[1])
    head(M(lathe([(.0275,-.004),(.0355,-.004),(.0365,0),(.0365,.007),(.034,.0095),(.0335,.017),(.031,.0195),(.0272,.0195),(.0262,.015),(.0262,.004)],40,cap=False)),'acier',1,30)
    head(M(lathe([(.0268,.0085),(.0225,.0125),(.015,.0152),(.007,.0163),(.0015,.0166)],32)),'lueur',1,80)
    for i in range(8):
        a=i*math.pi/4+.39;v,f=lathe([(.0024,0),(.0024,.003),(.0014,.004)],6);head(M((v+A([math.cos(a)*.0353,.0068,math.sin(a)*.0353]),f)),'laiton')
    # arcade de fer froncée
    pl=slab([(-.034,-.008),(-.030,-.011),(.030,-.007),(.036,.0),(.033,.010),(-.030,.012),(-.036,.004)],.007,[bev(.0018,2)]);v=pl[0]*A([s,1,1]);f=pl[1] if s>0 else [q[::-1] for q in pl[1]];OB=A([s*.0405,.0305,.1195])
    head((place(v,OB,z=(s*.24,.42,.88),x=(1,s*.30,-s*.22)),f),'plaque')
    for x in(-.024,0,.024):v,f=lathe([(.0032,0),(.0032,.003),(.0018,.0045)],8);q=rot(v,(1,0,0),90)+A([x,.001,.0035]);head((place(q,OB,z=(s*.24,.42,.88),x=(1,s*.30,-s*.22)),f),'acier')
    # sangles du masque et cartouche de joue
    head(strap(crv([(s*.070,.040,.078),(s*.094,.034,.030),(s*.099,.022,-.02)],12),.014,.0035,A([[s,.0,.35]]*12)),'cuir');head(strap(crv([(s*.066,-.062,.070),(s*.088,-.050,.020),(s*.092,-.03,-.035)],12),.014,.0035,A([[s,-.1,.3]]*12)),'cuir')
    ax2=nz(A([s*.86,-.36,.36]));o2=A([s*.050,-.064,.083]);head((place(lathe([(.020,0),(.021,.006),(.021,.012),(.0245,.014),(.0245,.034),(.0225,.037),(.017,.037),(.016,.034)],24)[0],o2,y=ax2),lathe([(1,0)]*8,24)[1]),'acier',1,35)
    for i in range(4):v,f=torus(.0247,.0011,24,5);head((place(v+A([0,.018+i*.0042,0]),o2,y=ax2),f),'arme_noir',1,80)
# soupape centrale, tuyau annelé jusqu'à la boîte
va=nz(A([0,-.36,.93]));vo=A([0,-.075,.108]);M=lambda VF:(place(VF[0],vo,y=va),VF[1])
head(M(lathe([(.030,-.008),(.037,-.004),(.0385,.002),(.0385,.008),(.034,.011),(.0335,.022),(.030,.026),(.022,.026),(.021,.022)],36)),'acier',1,30);head(M(lathe([(.0205,.02),(.0205,.0255),(.012,.0275)],28)),'arme_noir',1,30)
for i in range(3):v,f=box(.028-abs(i-1)*.007,.003,.0026,.0008);head(M((v+A([0,.0285,(i-1)*.0085]),f)),'acier')
for i in range(6):a=i*math.pi/3+.52;v,f=lathe([(.003,0),(.003,.003),(.0018,.0042)],8);head(M((v+A([math.cos(a)*.0365,.007,math.sin(a)*.0365]),f)),'laiton')
t0=H(A([0,-.108,.100])+MO);t1=bx+A([0,.060,0]);pts=crv([t0,t0+A([-.006,-.035,.030]),(t0+t1)/2+A([-.026,-.01,.072]),t1+A([.010,.045,.022]),t1],72);rr=.0215+.0028*np.sin(np.arange(72)*math.pi/2)
V,F=sweep(pts,rr,n=14,up=(1,0,0));b.add(V,F,'gomme',lambda P,W,ix:(W.__setitem__((slice(None),ix['head']),ss(t1[1]+.02,t0[1]-.01,P[:,1])),W.__setitem__((slice(None),ix['spine01']),1-ss(t1[1]+.02,t0[1]-.01,P[:,1]))),1,60)
for q,ax in((t0,A([0,1,-.35])),):v,f=lathe([(.0215,-.016),(.024,-.014),(.024,.004),(.021,.008)],20);b.add(place(v,q,y=ax),f,'acier','head',1,35)
MO=A([0,0,0.])
# casque : le profil de Low Ruins, plus fin
def pt(a,v,e):
    x,y,z=pt_(a,v,e);y+=.012;z+=.003;return(x*1.02,y*math.cos(.05)+z*math.sin(.05),z*math.cos(.05)-y*math.sin(.05))
def pt_(a,v,e):
    s_,c=math.sin(a),math.cos(a);rx=.1135+e;rz=(.12 if c>0 else .136)+e;y0=.052
    if v<.72:f=v/.72*math.pi/2;r=math.sin(f)**.86;return(s_*rx*r,y0+math.cos(f)**.92*(.108+e),c*rz*r-.004)
    k=(v-.72)/.28;q=(.012+.021*max(0,c)**2.2+.016*max(0,-c)**1.5)*k**1.7;d=(1-c)/2;yb_=.041-.066*min(1,max(0,(d-.16)/.34))**1.4-.016*max(0,d-.55);return(s_*(rx+q),y0+(yb_-y0)*k,c*(rz+q*1.15)-.004)
n,m=64,26;V=[pt(0,1e-4,0)];V=[];F=[]
for i in range(n):
    for j in range(m+1):V.append(pt(i/n*2*math.pi,max(1e-3,j/m),.004))
for i in range(n):
    for j in range(m):k=(i+1)%n;F.append((i*(m+1)+j,i*(m+1)+j+1,k*(m+1)+j+1,k*(m+1)+j))
V,F=weld(V,F,2e-4);HV=bl(V,F,[sol(.005,-1),bev(.0015,2,45)]);head(HV,'casque',1,45)
head(sweep([pt(i/80*2*math.pi,1,.004) for i in range(81)],.0036,n=8),'casque',1,70)
# bandeau de cuir, boucle, ergots, plaque frontale, rail
bd=A([A(pt(i/72*2*math.pi,.70,.0065)) for i in range(73)]);head(strap(bd,.021,.004,nz(bd*A([1,0,1]))),'cuir')
for s in(1,-1):
    v,f=lathe([(.0088,0),(.0088,.010),(.006,.013),(.003,.013)],14);p=A(pt(s*1.05,.58,.004));head((place(v,p,y=p*A([1,.2,1])),f),'casque')
    for a in(1.35,1.62,1.89):p=A(pt(s*a,.60,.012));v,f=box(.013,.012,.014,.0025);head((place(v,p,z=p*A([1,.15,1])),f),'arme_noir')
    q=A([A(pt(s*a,.60,.0068)) for a in np.linspace(1.2,2.05,9)]);head(strap(q,.010,.004,nz(q*A([1,0,1]))),'arme_noir')
p=A(pt(0,.52,.0055));v,f=box(.044,.032,.006,.002);head((place(v,p,z=(0,.36,1)),f),'arme_noir');v,f=box(.020,.018,.012,.003);head((place(v+A([0,-.001,.004]),p,z=(0,.36,1)),f),'acier')
for x,y in((-.017,.011),(.017,.011),(-.017,-.011),(.017,-.011)):v,f=lathe([(.0024,0),(.0024,.003),(.001,.004)],8);head((place(rot(v,(1,0,0),90)+A([x,y,.003]),p,z=(0,.36,1)),f),'acier')
# encoches de victoires grattées sur le flanc
for i in range(5):
    a=-.60-i*.06;q=[A(pt(a if i<4 else -.56-.26*k,.40+.10*k,.0046)) for k in np.linspace(0,1,5)];head(sweep(q,.0016,.0009,4),'peinture',1,80)
# mentonnière
for s in(1,-1):head(strap(crv([(s*.108,.0,-.01),(s*.098,-.06,.02),(s*.062,-.115,.052),(0,-.135,.066)],14),.012,.003,nz(A([[s,-.4,.2]]*14))),'cuir')
# ---- armes
c96(b,'R')
bl_=[(.0,0),(.015,0),(.0165,.06),(.0175,.17),(.012,.225),(-.004,.275),(-.0140,.215),(-.0155,.205),(-.0155,.0)]
v,f=slab([(x,y) for x,y in bl_],.0046,[]);v=A(v);ed=(v[:,0]>.0085);v[ed,2]*=.12;v=v[:,[2,1,0]];f=[q[::-1] for q in f];b.add(main_(b,'L',v+A([0,.064,0])),f,'lame','armeL',1,20)
b.add(main_(b,'L',box(.013,.009,.05,.002)[0]+A([0,.060,.002])),box(.013,.009,.05,.002)[1],'arme_acier','armeL')
v,f=lathe([(.010,-.058),(.0135,-.054),(.0128,-.03),(.0140,-.005),(.0128,.02),(.0135,.045),(.011,.056)],14,.8,1.15);b.add(main_(b,'L',v),f,'arme_noir','armeL');
for i in range(6):v,f=torus(.0137,.0012,14,5);b.add(main_(b,'L',v*A([.82,1,1.17])+A([0,-.04+i*.015,0])),f,'gomme','armeL',1,80)
v,f=lathe([(.012,-.070),(.0145,-.067),(.0145,-.058),(.011,-.056)],14,.85,1.15);b.add(main_(b,'L',v),f,'arme_acier','armeL')
M_=dict(gilet=dict(c='#34383c',r=.9,k='tissu'),cuivre=dict(c='#8a4f2c',r=.4,m=.9,k='metal'),drap=dict(c='#1f2226',r=.95,k='tissu'),capote=dict(c='#1b1c20',r=.96,k='tissu',ds=True),sangle=dict(c='#2f3134',r=.9,k='tissu'),poche=dict(c='#2f3336',r=.92,k='tissu'),plaque=dict(c='#2c3036',r=.44,m=.55,k='metal'),casque=dict(c='#2b2f34',r=.42,m=.55,k='metal'),acier=dict(c='#5b6067',r=.38,m=.9,k='metal'),cuir=dict(c='#111113',r=.5,k='cuir'),gomme=dict(c='#16181b',r=.5,k='gomme'),laiton=dict(c='#a07a3c',r=.35,m=.9,k='metal'),noyer=dict(c='#5a3019',r=.45,k='bois'),
 arme_noir=dict(c='#141619',r=.42,m=.5,k='metal'),arme_acier=dict(c='#454b53',r=.32,m=.9,k='metal'),lame=dict(c='#aab0b8',r=.22,m=.95,k='metal'),rouge=dict(c='#a3141c',r=.85,k='tissu',ds=True),rouge_peint=dict(c='#a81c22',r=.8),peinture=dict(c='#b9b7aa',r=.85),lueur=dict(c='#3a0402',r=.08,e=[1,.022,.012],ao=0))
g=[[12,28,20],[62,78,52]];pose=dict(y=-.052,rot=dict(root=[4,10,0],spine05=[3,-3,0],spine03=[4,-4,0],spine01=[4,-6,0],neck01=[2,3,0],head=[3,4,-2]),aim={'clavicle_L':['upperarm01_L',[1,.10,.02]],'clavicle_R':['upperarm01_R',[-1,.08,.06]],'upperarm01_L':['lowerarm01_L',[.66,-1,-.10]],'lowerarm01_L':['wrist_L',[.02,-.66,.80]],'upperarm01_R':['lowerarm01_R',[-.62,-1,-.04]],'lowerarm01_R':['wrist_R',[-.02,-.62,.80]]},pieds=dict(L=dict(x=.235,z=.17,yaw=20),R=dict(x=-.235,z=-.15,yaw=-30)),main=dict(R=dict(d=[-.02,-.42,.90],up=[.10,.90,.42],poing=g),L=dict(d=[-.22,-.60,.72],up=[.10,.72,.66],poing=[[62,78,52]]*2)))
if __name__=='__main__':b.export('out/brother.glb',M_,os_armes(b,.03,.03)+robe_os(yb,.62)+[(d['os'],'spine01',A(d['main'])) for d in DOS.values()]+[('col'+d['os'][-1],'spine01',A(d['main'])) for d in DOS.values()],meta=dict(pose=pose,pts=dict(dos=DOS,lame=['armeL',main_(b,'L',A([[0,.08,0]]))[0].tolist(),main_(b,'L',A([[0,.335,0]]))[0].tolist()],canon=bouche(b,'R'))))
