# Le Taureau d'airain : bronze creux, une fournaise dans le ventre.
import sys;sys.path.insert(0,'/home/claude/perso')
from corps import *
b=homme();b.parts=[]
PIV=dict(cou=(0,1.14,.72),tete=(0,1.10,1.12),queue=(0,1.24,-.95),avL=(.215,.86,.50),avL2=(.215,.52,.45),avR=(-.215,.86,.50),avR2=(-.215,.52,.45),arL=(.205,.80,-.70),arL2=(.215,.50,-.90),arR=(-.205,.80,-.70),arR2=(-.215,.50,-.90))
def poids(P,W,ix):
    x,y,z=P.T;c=ss(.62,.98,z)*ss(.62,.80,y);t=ss(1.05,1.24,z)*ss(.60,.72,y)*c;q=ss(-.97,-1.05,z)*ss(.40,.44,y)*(np.abs(x)<.30);q=np.maximum(q,(z<-1.14)*1.)
    W[:,ix['tete']]=t;W[:,ix['cou']]=c-t;W[:,ix['queue']]=q;r=1-c;r=r*(1-q)
    for n,s_,z0,yk,zk in(('avL',1,.50,.52,.45),('avR',-1,.50,.52,.45),('arL',1,-.72,.50,-.90),('arR',-1,-.72,.50,-.90)):
        k=ss(.02,.10,x*s_)*ss(.92,.70,y)*ss(.40,.26,np.abs(z-z0))*(1 if n[0:2]=='ar' else 1);k=np.maximum(k,(y<.45)*(x*s_>0)*(np.abs(z-z0)<.55));b_=ss(yk+.07,yk-.07,y);W[:,ix[n]]=r*k*(1-b_);W[:,ix[n+'2']]=r*k*b_
    W[:,ix['root']]=np.clip(1-W.sum(1),0,1)
def AJ(V,F,m,o='root',c=1.,cr=38):b.add(V,F,m,poids if o=='root' else o,c,cr)
def pat(V,F,m='bronze',m2='patine',f=3.2,s=.06,haut=.35,cr=50,col=1.):
    V=np.asarray(V);F=[tuple(q) for q in F];c=A([V[list(q)].mean(0) for q in F]);n=nz(A([np.cross(V[q[1]]-V[q[0]],V[q[2]]-V[q[0]]) for q in F]));k=noise(c,f)*.8+noise(c+7,f*2.7)*.35+haut*(n[:,1]-.25)>s
    for M,ok in((m,~k),(m2,k)):
        g=[q for q,o in zip(F,ok) if o]
        if g:
            u=sorted({i for q in g for i in q});r={o:i for i,o in enumerate(u)};AJ(V[u],[tuple(r[i] for i in q) for q in g],M,'root',col,cr)
def patte(P,s,av,leve=0):
    x=s*(.215 if av else .205)
    if av:
        a,k,c,f=((x,.84,.50),(x,.52,.45),(x,.17,.47),(x,.03,.51)) if not leve else ((x,.84,.52),(x*1.02,.62,.80),(x*1.02,.34,.62),(x*1.02,.24,.52))
        q=S.ell(P,(s*.235,1.02,.46),(.150,.33,.21));q=smin(q,S.cap(P,a,k,.125,.078),.07);q=smin(q,S.ell(P,A(k)+A([0,0,.012]),(.078,.085,.082)),.03);q=smin(q,S.cap(P,k,c,.064,.050),.035)
    else:
        a,k,c,f=(x,.78,-.70),(x*1.05,.50,-.90),(x*1.05,.17,-.80),(x*1.05,.03,-.76)
        q=S.ell(P,(s*.20,.95,-.68),(.160,.32,.25));q=smin(q,S.cap(P,a,k,.140,.074),.07);q=smin(q,S.ell(P,A(k)+A([0,.02,-.03]),(.060,.080,.085)),.03);q=smin(q,S.cap(P,k,c,.062,.050),.03)
    q=smin(q,S.ell(P,c,(.064,.060,.068)),.02)
    d=nz(A(f)-A(c));q2=S.cap(P,A(c)+d*.05,A(f)+d*.06,.062,.105);q2=smax(q2,-( (P-A(f))@d*-1+ .035)*-1 if 0 else ((P-A(f))@d-.035),.006);fe=S.box(P,A(f)+A([0,.0,.08]),(.008,.09,.10));q2=smax(q2,-fe,.006)
    return smin(q,q2,.010)
def corps_(P):
    X=np.abs(P[...,0]);Pm=np.stack([X,P[...,1],P[...,2]],-1)
    q=S.ell(P,(0,1.02,.42),(.33,.43,.44));q=smin(q,S.ell(P,(0,.99,-.18),(.335,.355,.62)),.12);q=smin(q,S.ell(P,(0,1.07,-.68),(.27,.31,.32)),.12);q=smin(q,S.ell(P,(0,1.38,.36),(.19,.22,.34)),.12)
    q=smin(q,S.cap(P,(0,1.22,.60),(0,1.16,1.00),.325,.245),.10);q=smin(q,S.cap(P,(0,.74,.62),(0,.90,1.02),.085,.060),.10)
    # tête basse
    t=S.ell(P,(0,1.12,1.16),(.185,.175,.190));t=smin(t,S.cap(P,(0,1.03,1.25),(0,.82,1.39),.135,.110),.07);t=smin(t,S.ell(P,(0,.795,1.42),(.125,.072,.080)),.04);t=smin(t,S.cap(Pm,(.0,1.215,1.24),(.150,1.165,1.21),.052,.050),.025);t=smin(t,S.cap(Pm,(.075,1.02,1.22),(.085,.88,1.33),.045,.030),.03)
    t=smax(t,-S.ell(Pm,(.140,1.085,1.290),(.044,.026,.044)),.012);t=smax(t,-S.ell(Pm,(.058,.812,1.500),(.030,.030,.034)),.010)
    m_=S.cap(P,(0,.80,1.29),(0,.705,1.370),.085,.070);t=smin(t,m_,.018)      # mâchoire
    t=smax(t,-S.box(P,(0,.742,1.452),(.105,.016,.075),.008),.006)
    q=smin(q,t,.045)
    for s,av,l in((1,1,0),(-1,1,0),(1,0,0),(-1,0,0)):q=smin(q,patte(P,s,av,l),.030)
    # plis de peau au garrot et au cou, puis joints de plaques
    r=np.abs(np.sin(P[...,2]*24+P[...,1]*7+np.sin(P[...,1]*9)))**6;q=q+.012*r*ss(.62,.76,P[...,2])*ss(1.08,.98,P[...,2])
    for z0,k in((.10,.05),(-.46,.04)):q=q+.010*np.exp(-((P[...,2]-z0-.10*(P[...,1]-1.0))/.0075)**2)*ss(.50,.62,P[...,1])
    q=q+.009*np.exp(-((P[...,1]-1.02-.05*np.sin(P[...,2]*3))/.0070)**2)*ss(.12,.08,P[...,2])*ss(-.94,-.86,P[...,2])*(X>.12)
    # la porte de la fournaise, des deux côtés ; les fentes du poitrail
    d=smax(S.box(P,(0,.92,-.17),(.60,.155,.165),.02),-(P[...,1]*0-1),.001);d=np.minimum(d,S.cap(P,(-.6,1.07,-.17),(.6,1.07,-.17),.165));q=smax(q,-d,.008)
    for cy,cz,R0 in((1.06,.44,.20),(1.02,-.66,.20)):
        dy,dz=P[...,1]-cy,P[...,2]-cz;rr=np.hypot(dy,dz);a=np.arctan2(dy,dz);g=np.abs(((rr/.050-a/(2*math.pi))%1)-.5);q=q+.010*np.exp(-(g/.13)**2)*ss(R0+.03,R0-.01,rr)*(X>.16)
    for i in range(4):q=smax(q,-S.cap(Pm,(.04,.985-.085*i,1.02-.05*i),(.44,1.10-.08*i,.62-.03*i),.017),.006)
    return q
V,F=sdf(corps_,(-.48,-.03,-1.10),(.48,1.66,1.58),float(sys.argv[1]) if len(sys.argv)>1 else .0125,.35);pat(V,F)
bv=surface_((V,F));tr=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(f) for f in F])
def sur(o,d):
    r=tr.ray_cast(Vector(o),Vector(d));return (A(r[0]),A(r[1])) if r[0] else None
def rivet(p,n,r=.013):
    v,f=lathe([(r,-r*.5),(r,r*.2),(r*.7,r*.6),(r*.25,r*.75)],8);AJ(place(v,p,y=n),f,'or','root',1,60)
for z0 in(.10,-.46):
    for y in np.arange(.66,1.42,.075):
        for s in(1,-1):
            for dz in(-.032,.032):
                h=sur((s*.9,y,z0+.10*(y-1)+dz),(-s,0,0))
                if h:rivet(*h)
# le feu
fe=lambda P:S.ell(P,(0,.985,-.17),(.255,.235,.30))+.030*noise(P,9)
v,f=sdf(fe,(-.32,.68,-.52),(.32,1.28,.18),.022);AJ(v,f,'feu','root',1,30)
fe2=lambda P:S.ell(P,(0,.96,-.17),(.275,.10,.17))+.035*noise(P,14)
v,f=sdf(fe2,(-.34,.82,-.40),(.34,1.10,.06),.02);AJ(v,f,'feu2','root',1,30)
v,f=ball(.10,12,8,(2.0,1.7,1.5));AJ(v+A([0,.86,.66]),f,'feu','root')
v,f=box(.17,.012,.06,0);AJ(v+A([0,.742,1.415]),f,'feu','root')
for s in(1,-1):
    v,f=ball(.018,8,6);AJ(v+A([s*.138,1.086,1.300]),f,'feu','root')
# cadre et grille de la porte ; battant ouvert
for s in(1,-1):
    P=[(0,-.150,-.170)]+[(0,-.150+.29*t,-.170) for t in(.5,1)]+[(0,.14+.165*math.sin(a),-.17*math.cos(a)) for a in np.linspace(.25,math.pi-.25,9)]+[(0,.14,.17),(0,0,.17),(0,-.150,.170)]
    Q=[]
    for p in P:
        h=sur((s*.9,.93+p[1],-.17+p[2]*1.08),(-s,0,0));Q.append(h[0]+h[1]*.006 if h else A([s*.33,.93+p[1],-.17+p[2]*1.08]))
    v,f=sweep(gaussian_filter(A(Q),(.5,0)),.022,.016,8,up=(s,0,0));AJ(v,f,'or','root')
    for z in np.linspace(-.115,.115,4):
        v,f=sweep([(s*.315,.785,-.17+z),(s*.335,.93,-.17+z),(s*.318,1.20-abs(z)*.5,-.17+z)],.011,.011,6);AJ(v,f,'fer','root')
    if s>0:
        c=[(-.165,-.15),(.165,-.15),(.165,.13)]+[(.165*math.cos(a),.13+.165*math.sin(a)) for a in np.linspace(.2,math.pi-.2,9)]+[(-.165,.13)];v,f=slab(c,.020,[bev(.004,1)]);v=place(v,(s*.40,.93,-.46),z=(-.75,0,.66) if 0 else (.55,0,.83),y=(0,1,0));pat(v,f)
        for y in(-.10,.02,.14):
            w,g=box(.30,.026,.012,.003);AJ(place(w+A([0,y,.016]),(s*.40,.93,-.46),z=(.55,0,.83),y=(0,1,0)),g,'or','root')
# cornes, annelées, dorées au bout
for s in(1,-1):
    C=crv([(s*.13,1.21,1.13),(s*.34,1.24,1.10),(s*.55,1.24,1.22),(s*.60,1.30,1.46),(s*.50,1.44,1.66)],40);r=np.linspace(1,0,40)**.70*.084+.003;r=r*(1+.07*(np.sin(np.linspace(0,60,40))>0)*(np.linspace(0,1,40)<.55))
    v,f=sweep(C[:27],r[:27],None,12);AJ(v,f,'corne','root',1,40);v,f=sweep(C[26:],r[26:]*1.06,None,12);AJ(v,f,'or','root',1,50)
    v,f=sweep(crv([(s*.13,1.13,1.10),(s*.24,1.10,1.06),(s*.33,1.05,1.03)],8),[.022,.034,.046,.052,.050,.040,.026,.008],[.010]*8,8,up=(0,1,.5));pat(v,f)
# plaque frontale dorée, posée sur le chanfrein ; arcades qui couvrent les yeux
G=[]
for v_ in np.linspace(0,1,9):
    y=1.30-.50*v_;w=.135*(1-v_)**.8+.030
    for u in np.linspace(-1,1,7):
        h=sur((u*w,y+.10,2.2),(0,-.10/(2.2-1.35)*1,-1));G.append(h[0]+h[1]*.014 if h else A([u*w,y,1.3]))
v,f=bl(A(G),[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(8) for j in range(6)],[sol(.022,1),bev(.004,1)]);AJ(v,f,'or','root',1,30)
for s_ in(1,-1):
    P=[]
    for t in np.linspace(0,1,7):
        h=sur((s_*2,1.150-.030*t+.03*math.sin(t*3),1.36-.17*t),(-s_,0,-.25));P.append(h[0]+h[1]*.018 if h else A([s_*.17,1.15,1.3]))
    v,f=sweep(P,[.012,.026,.034,.034,.030,.022,.008],[.012,.020,.026,.026,.022,.016,.006],8,up=(s_,.6,0));AJ(v,f,'bronze','root')
# le métal se fend sous la chaleur
R=np.random.RandomState(11)
def fente(o,d,dr,n,r0,k=0):
    h=sur(o,d)
    if not h:return
    p,nm=h;P=[p+nm*.001];N=[nm];dr=A(dr,float)
    for i in range(n):
        dr=nz(dr-nm*(dr@nm)+R.normal(size=3)*.75*(1 if i%2 else .4));q=p+dr*R.uniform(.030,.060);h=sur(q+nm*.10,-nm)
        if not h or np.linalg.norm(h[0]-p)>.13:break
        p,nm=h;P.append(p+nm*.001);N.append(nm)
        if k<2 and R.rand()<.30:fente(p+nm*.1,-nm,np.cross(nm,dr)*(1 if R.rand()<.5 else -1)+dr*.4,n//2,r0*.65,k+1)
    if len(P)>3:
        r=np.linspace(1,.12,len(P))*r0;v,f=sweep(P,r,r*.45,6,up=A(N));AJ(v,f,'feu' if k else 'feu2','root',1,60)
for s_ in(1,-1):
    for y,z,dy,dz in((1.18,.02,.6,.9),(.80,.03,-.5,.9),(1.22,-.30,.8,-.4),(.78,-.36,-.4,-.9),(1.02,.60,.1,1),(.72,.40,.4,.7)):fente((s_*.9,y,z),(-s_,0,0),(0,dy,dz),11,.0125)
# crinière du garrot : mèches de bronze
R=np.random.RandomState(3)
for i in range(150):
    z=R.uniform(.30,1.22);x=R.uniform(-1,1)*(.13+.05*(z<.8));h=sur((x,2.2,z),(0,-1,0))
    if not h:continue
    p,n=h;l=R.uniform(.09,.16);d=nz(A([np.sign(x+1e-6)*(.3+abs(x)*3),-.35,-.45+R.normal()*.25]));v,f=sweep([p-n*.01,p+n*.030+d*l*.35,p+n*.022+d*l*.75,p+n*.002+d*l],[.020,.024,.017,.002],[.011,.014,.010,.002],6,up=n);AJ(v,f,'patine' if R.rand()<.45 else 'bronze','root',.92,60)
# le feu sort par l'échine
for i in range(64):
    z=R.uniform(-.62,.95);x=R.normal()*.045;h=sur((x,2.2,z),(0,-1,0))
    if not h:continue
    p,n=h;l=R.uniform(.10,.26)*(1.15-abs(z-.3)*.5);d=nz(A([x*3,1,-.75+R.normal()*.2]));v,f=sweep([p-n*.02,p+d*l*.35,p+d*l*.72+A([0,0,-.02]),p+d*l+A([0,.02,-.05])],[.034,.030,.016,.001],[.020,.018,.010,.001],6,up=n);AJ(v,f,'feu' if i%3 else 'feu2','root',1,60)
# queue, anneau, chaînes rompues
v,f=sweep(crv([(0,1.24,-.95),(0,1.20,-1.12),(.05,.92,-1.22),(.10,.62,-1.18),(.16,.44,-1.26)],26),np.linspace(.042,.020,26),None,8);pat(v,f)
for i in range(14):
    a=R.uniform(0,6.3);v,f=sweep(crv([(.15,.50,-1.24),(.16+.05*math.cos(a),.36,-1.26+.05*math.sin(a)),(.17+.03*math.cos(a),.20,-1.28+.04*math.sin(a))],8),[.018,.022,.022,.020,.017,.012,.007,.001],None,6);AJ(v,f,'bronze','root',.9,60)
v,f=torus(.062,.012,24,8);AJ(place(v,(0,.745,1.51),y=(0,.5,1)),f,'or','root')
def chaine(o,d,n,g=.03):
    p=A(o);d=A(d,float)
    for i in range(n):
        v,f=torus(.034,.0095,14,6);v=v*A([1,1,1.5]);z=nz(d);y=nz(np.cross(z,A([1,0,0]) if i%2 else A([0,1,.1])));AJ(place(v,p,y=y,z=z),f,'fer','root');p=p+z*.074;d=d+A([0,-g*9,0])*.25;
        if p[1]<.02:d[1]=.02;p[1]=.02
for x,z in((.215,.46),(.215,-.86),(-.215,-.86)):
    v,f=lathe([(.085,-.035),(.100,-.03),(.100,.03),(.085,.035)],18);AJ(v+A([x,.27,z]),f,'fer','root');chaine((x+(.09 if x>0 else -.09),.26,z),(.8 if x>0 else -.8,.1,-.2),9)
v,f=lathe([(.085,-.035),(.100,-.03),(.100,.03),(.085,.035)],18);AJ(v+A([-.215,.27,.46]),f,'fer','root');chaine((-.30,.26,.46),(-.5,-.1,.2),7)
M_=dict(bronze=dict(c='#54341d',r=.5,k='metal',m=.5),patine=dict(c='#3d8273',r=.8,k='tissu'),or_=0,fer=dict(c='#2c2a2b',r=.6,k='metal'),corne=dict(c='#e8dcc2',r=.6,k='tissu'),feu=dict(c='#ff7a1e',r=1,ao=0),feu2=dict(c='#ffd65a',r=1,ao=0));M_['or']=dict(c='#d79a2e',r=.4,k='metal',m=.6);del M_['or_']
b.export('/home/claude/perso/out/taureau.glb',M_,[(n,{'tete':'cou','avL2':'avL','avR2':'avR','arL2':'arL','arR2':'arR'}.get(n,'root'),A(p)) for n,p in PIV.items()])
