# Le Temple qui rampe : un temple peint, long comme une rue. Les colonnes sont des pattes, la façade est une gueule.
import sys;sys.path.insert(0,'/home/claude/perso')
from corps import *
b=homme();b.parts=[];R=np.random.RandomState(5)
EX=[]
def ad(vf,m,T=None,col=1.,cr=35,o='root'):
    v=np.asarray(vf[0]);b.add(T(v) if T else v,vf[1],m,o,col,cr)
def colonne(H,r,rompu=0,n=12):
    """Colonne cannelée debout, base en y=0 ; rend [(VF, matière)]."""
    pr=[];K=7
    for k in range(K+1):
        t=k/K;pr.append((r*(1.0-.17*t**1.4),H*t))
    V=[];F=[];N=n*2
    for rr,y in pr:
        for i in range(N):
            a=i/N*2*math.pi;q=rr*(1-.085*(i%2));yy=y
            if rompu and y>=H-1e-6:yy=H+rompu*(math.sin(a*2+1)*.5+math.sin(a*3)*.35)
            V.append((math.sin(a)*q,yy,math.cos(a)*q))
    for j in range(K):
        for i in range(N):k=(i+1)%N;F.append((j*N+i,j*N+k,(j+1)*N+k,(j+1)*N+i))
    F.append(tuple(range(N-1,-1,-1)));F.append(tuple(K*N+i for i in range(N)));o=[((A(V),F),'marbre')]
    if not rompu:
        o.append((lathe([(r*.86,H-.004),(r*1.02,H+r*.22),(r*1.30,H+r*.42),(r*1.32,H+r*.55)],n),'marbre'));v,f=box(r*2.9,r*.34,r*2.9,r*.05);o.append(((v+A([0,H+r*.72,0]),f),'marbre'));o.append((lathe([(r*.90,H-r*.10),(r*.93,H-r*.05),(r*.90,H)],n),'rouge'))
    return o
def patte_(s,H,r,lev,av):
    global GEN
    GEN=None
    """Une patte : fût incliné, genou de tambours, pied de colonne plus fin."""
    g=[];hx=s*.30;kx=s*(.62+.05*lev);ky=.40+.30*lev;kz=av*.10;fx=s*(.70+.04*R.rand());fy=.0 if lev<.05 else .30*lev;fz=av*.22+.05*R.normal()
    a,k,f=A([hx,.80,0]),A([kx,ky,kz]),A([fx,fy,fz])
    GEN=(a,k)
    for u_,(p,q,rr) in enumerate(((a,k,r),(f,k,r*.80))):
        L=np.linalg.norm(q-p);
        for vf,m in colonne(L*.94,rr):
            g.append(((place(vf[0],p,y=q-p),vf[1]),m,u_))
    v,f2=ball(r*1.45,14,9);g.append(((v+k,f2),'marbre',1));v,f2=torus(r*1.50,r*.22,16,5);g.append(((place(v,k,y=(0,0,1)),f2),'or',1))
    return g
def travee(L,w,ech,i,abime=0.):
    """Un tronçon de temple : toit à deux pans, entablement, plafond. Avance vers +Z."""
    g=[];e=.10;hm=.30*ech
    # corps : cella
    v,f=box(w*1.25,.36*ech,L*1.14,.008);g.append(((v+A([0,.86*ech-.02,0]),f),'mur'))
    for s in(1,-1):
        v,f=box(.07,.085*ech,L*.99,.006);g.append(((v+A([s*w*.80,1.03*ech,0]),f),'marbre'))        # architrave
        v,f=box(.055,.085*ech,L*.99,.003);g.append(((v+A([s*w*.80,1.115*ech,0]),f),'bleu'))
        for z in np.linspace(-L*.42,L*.42,5):
            v,f=box(.066,.080*ech,L*.075,.003);g.append(((v+A([s*w*.80,1.115*ech,z]),f),'marbre'))
            v,f=box(.070,.014,L*.09,.002);g.append(((v+A([s*w*.80,1.070*ech,z]),f),'rouge'))
        v,f=box(.15,.030*ech,L*.995,.004);g.append(((v+A([s*w*.82,1.172*ech,0]),f),'marbre'))
        # pan de toit et tuiles
        p0=A([s*w*.98,1.185*ech,0]);p1=A([0,(1.185+.34)*ech,0]);d=nz(p1-p0);n=nz(np.cross(d,A([0,0,1]))*(-s) if 0 else A([s*d[1],abs(d[0]),0]));LL=np.linalg.norm(p1-p0)
        v,f=box(LL,.030,L*.99,.004);g.append(((place(v,(p0+p1)/2,x=d*1.,z=(0,0,1)) if 0 else (np.outer(v[:,0],d)+np.outer(v[:,1],n)+np.outer(v[:,2],A([0,0,1]))+(p0+p1)/2),f),'tuile'))
        for z in np.linspace(-L*.44,L*.44,6):
            if R.rand()<abime:continue
            v,f=sweep([p0+n*.022+A([0,0,z])-d*.02,(p0+p1)/2+n*.026+A([0,0,z]),p1+n*.018+A([0,0,z])],.020,.018,6,up=(0,0,1));g.append(((v,f),'tuile2'))
            v,f=ball(.026,8,6);g.append(((v+p0+n*.02+A([0,0,z])-d*.02,f),'or' if int(z*100)%2 else 'tuile2'))
    v,f=sweep([(0,1.545*ech,-L*.5),(0,1.545*ech,L*.5)],.040,.036,8);g.append(((v,f),'tuile2'))
    if i%2==0:
        v,f=slab([(-.055,0),(.055,0),(.075,.07),(.030,.13),(0,.20),(-.030,.13),(-.075,.07)],.030,[bev(.005,1)]);g.append(((place(v,(0,1.56*ech,0),z=(0,0,1),y=(0,1,-.35)),f),'or'))
    return g
# l'échine, à plat et droite : chaque travée a son os, chaque patte en a deux
N=15;L=.46
def vase(H):
    'un brasero : pied, coupe, flammes'
    g=[(lathe([(.030,0),(.016,.03),(.016,H),(.060,H+.03),(.075,H+.075),(.066,H+.075)],12),'or')]
    for k in range(6):
        a=k/6*6.283+R.rand();r_=.030*(k>0);l=R.uniform(.10,.19)*(1.3 if k==0 else 1);p=A([math.cos(a)*r_,H+.06,math.sin(a)*r_]);v,f=sweep([p,p+A([0,l*.4,0]),p+A([math.cos(a)*.02,l*.75,math.sin(a)*.02]),p+A([0,l,0])],[.020,.026,.014,.001],None,6);g.append(((v,f),'feu' if k%2 else 'feu2'))
    return g
for i in range(N):
    k=i/(N-1);ech=.60+.44*min(1,k*1.5);w=.40*ech;z=(i-(N-1))*L-.55;o='s%d'%i;EX.append((o,'root',A([0,.86*ech,z])));T=lambda v,z=z:np.asarray(v)+A([0,0,z])
    for vf,m in travee(L*1.02,w,ech,i,.12+.25*(i<4)):ad(vf,m,T,col=.94+.06*R.rand(),o=o)
    v,f=sweep([(0,.60*ech,-L*.62),(0,.56*ech,0),(0,.60*ech,L*.62)],[.34*ech,.38*ech,.34*ech],[.26*ech,.30*ech,.26*ech],12);ad((v,f),'chair',T,.85,o=o)
    # côtes et lueur sous le ventre
    for q in(-.3,.0,.3):v,f=sweep([(math.sin(a)*.385*ech,.57*ech-math.cos(a)*.30*ech,q*L) for a in np.linspace(-1.5,1.5,14)],.020*ech,.014*ech,6,up=(0,0,1));ad((v,f),'marbre' if q else 'feu',T,o=o)
    for s_ in(1,-1):
        for vf,m,u_ in patte_(s_,.8,.056*ech,.12,.35 if i%2 else -.25):ad(vf,m,lambda v,T=T,e=ech:T(v*A([e,e,e])),o='%s%d%s'%('gd'[s_<0],i,'ab'[u_]))
        a_,k_=GEN;EX.append(('%s%da'%('gd'[s_<0],i),o,T(a_*ech)));EX.append(('%s%db'%('gd'[s_<0],i),'%s%da'%('gd'[s_<0],i),T(k_*ech)))
    if i in(3,6,9,12):
        for vf,m in vase(.16):
            for s_ in(1,-1):ad((np.asarray(vf[0])*1.15+A([s_*w*.62,1.30*ech,0]),vf[1]),m,T,o=o)
    if i==N-1:
        for s_ in(1,-1):
            v,f=sweep(crv([(s_*.34,.95*ech,.05),(s_*.40,.95,.35),(s_*.44,.92,.62)],10),.13,.12,10);ad((v,f),'mur',T,o=o)
# ---------------- la tête : façade, gueule ouverte
hp=A([0,.86,0.]);t=A([0,0,1.]);up=A([0,1.,0]);Q=lambda v,o=(0,0,0):place(np.asarray(v)+A(o),hp+t*.10-up*.86,y=up,z=t)
def Qr(v,d,piv):return Q(rot(np.asarray(v)-A(piv),(1,0,0),d)+A(piv))
W=.66;pv=(0,.86,-.30);OUV=-17   # mâchoire haute relevée
H_=lambda vf,m,c=1.:ad((Qr(vf[0],OUV,pv),vf[1]),m,None,c,o='haut')
EX+=[('tete','root',Q([(0,.86,-.45)])[0]),('haut','tete',Q([pv])[0]),('bas','tete',Q([(0,.55,-.42)])[0])]
v,f=box(W*2,.10,.86,.010);H_((v+A([0,1.02,.05]),f),'marbre');v,f=box(W*1.96,.10,.82,.004);H_((v+A([0,1.12,.05]),f),'bleu');v,f=box(W*2.12,.045,.94,.006);H_((v+A([0,1.19,.05]),f),'marbre')
for x in np.linspace(-W*.92,W*.92,11):
    v,f=box(.056,.096,.03,.003);H_((v+A([x,1.12,.455]),f),'marbre');v,f=box(.070,.016,.034,.002);H_((v+A([x,1.066,.455]),f),'rouge')
    if abs(x)<W*.9:
        v,f=lathe([(.030,0),(.032,.010),(.020,.016)],14);H_((place(v,(x+W*.092,1.12,.462),y=(0,0,1)),f),'or')
for s in(1,-1):
    for z in np.linspace(-.30,.38,5):v,f=box(.03,.096,.056,.003);H_((v+A([s*W*.975,1.12,z]),f),'marbre')
# fronton : le tympan porte l'oeil
zf=.50;v,f=slab([(-W*1.02,1.215),(W*1.02,1.215),(0,1.72)],.86,[]);H_((v+A([0,0,.05]),f),'fond')
for s in(1,-1):
    v,f=sweep([(s*W*1.10,1.215,zf-.02),(0,1.775,zf-.02)],.050,.045,shape=SQ,up=(0,0,1));H_((v,f),'marbre')
    v,f=sweep([(s*W*1.04,1.262,zf+.01),(0,1.735,zf+.01)],.018,.016,shape=SQ,up=(0,0,1));H_((v,f),'rouge')
    d=nz(A([-s*W*1.10,.56,0]));n=A([s*d[1],abs(d[0]),0]);c=A([s*W*.55,1.500,.05])
    v,f=box(W*1.24,.035,.98,.004);H_((np.outer(v[:,0],d)+np.outer(v[:,1],n)+np.outer(v[:,2],A([0,0,1]))+c+n*.03,f),'tuile')
    for z in np.linspace(-.40,.44,9):
        v,f=sweep([(s*W*1.13,1.225,z),(0,1.80,z)],.024,.022,6,up=(0,0,1));H_((v+n*.045,f),'tuile2')
        v,f=ball(.032,8,6);H_((v+A([s*W*1.14,1.232,z])+n*.03,f),'or')
v,f=sweep([(0,1.815,-.44),(0,1.815,.52)],.045,.040,8);H_((v,f),'tuile2')
for x,y,k in((0,1.84,1.5),(W*1.10,1.25,.95),(-W*1.10,1.25,.95)): # acrotères
    v,f=slab([(-.055,0),(.055,0),(.10,.06),(.085,.11),(.045,.10),(.050,.17),(0,.25),(-.050,.17),(-.045,.10),(-.085,.11),(-.10,.06)],.035,[bev(.006,1)]);H_((v*k+A([x,y,zf-.03]),f),'or')
oc=A([0,1.410,zf-.045])
v,f=slab([(.25*math.cos(a)*(1),.118*math.sin(a)*(1-.10*abs(math.cos(a)))) for a in np.linspace(0,2*math.pi,41)[:-1]],.05,[bev(.006,1)]);H_((v+oc,f),'ivoire')
v,f=lathe([(.105,0),(.105,.030),(.095,.036)],30);H_((place(v,oc+A([0,0,.02]),y=(0,0,1)),f),'feu');v,f=lathe([(.045,0),(.045,.046),(.036,.050)],22);H_((place(v,oc+A([0,0,.02]),y=(0,0,1)),f),'noir')
for a in np.linspace(0,2*math.pi,60)[:-1]:v,f=box(.009,.020,.02,0);H_((rot(v+A([0,0,0]),(0,0,1),math.degrees(a))+oc+A([.262*math.cos(a),.126*math.sin(a),.02]),f),'or')
for s in(1,-1):
    P=[oc+A([s*x,y,.02]) for x,y in((.27,-.01),(.34,-.055),(.42,-.095),(.50,-.125))];v,f=sweep(P,[.022,.018,.012,.004],[.014]*4,6,up=(0,0,1));H_((v,f),'or')
# les crocs : la colonnade de la façade, brisée en pointes
xs=np.linspace(-W*.88,W*.88,6)
for i,x in enumerate(xs):
    H=[.62,.50,.70,.40,.66,.56][i];P=[];V=[];F=[]
    def croc(H,r,n=36,K=12):
        V=[];F=[]
        for k in range(K+1):
            q=k/K;rr=r*(1-.10*q) if q<.55 else r*(.945)*(1-((q-.55)/.45)**1.5*.97)
            for j in range(n):a=j/n*2*math.pi;V.append((math.sin(a)*rr*(1-.085*(j%2)*(q<.8)),-H*q,math.cos(a)*rr+.10*q*q))
        for k in range(K):
            for j in range(n):m=(j+1)%n;F.append((k*n+j,(k+1)*n+j,(k+1)*n+m,k*n+m))
        F.append(tuple(range(n)));F.append(tuple(K*n+j for j in range(n-1,-1,-1)));return A(V),F
    v,f=croc(H,.075);H_((v+A([x,.985,.40]),f),'marbre');v,f=box(.215,.035,.215,.004);H_((v+A([x,.965,.40]),f),'marbre');v,f=lathe([(.076,0),(.104,.034),(.106,.044)],20);H_((v+A([x,.910,.40]),f),'rouge')
    for z in(.10,-.14):
        if i in(0,5):v,f=croc(H*.75,.060);H_((v+A([x,.985,z]),f),'marbre')
# mâchoire basse : l'emmarchement et ses tambours
B_=lambda vf,m,c=1.:ad((Qr(vf[0],22,(0,.55,-.42)),vf[1]),m,None,c,o='bas')
for k,(w,l,h) in enumerate(((W*2.10,1.02,.075),(W*1.98,.94,.075),(W*1.86,.86,.075))):v,f=box(w,h,l,.008);B_((v+A([0,.30+.075*k,.03+.0*k]),f),'marbre')
for i,x in enumerate(np.linspace(-W*.74,W*.74,5)):
    if i==2:continue
    H=[.26,.16,.30,.12,.22][i]
    for vf,m in colonne(H,.080,.05):B_((vf[0]+A([x,.482,.33]),vf[1]),m)
for s in(1,-1):
    for z in(.05,-.18):
        for vf,m in colonne(.16+.05*R.rand(),.062,.045):B_((vf[0]+A([s*W*.80,.482,z]),vf[1]),m)
v,f=box(W*1.5,.03,.60,.0);B_((v+A([0,.485,-.05]),f),'chair')
# gorge
def gorge(P):
    q=S.ell(P,(0,.86,-.42),(.60,.42,.32));q=smax(q,-S.ell(P,(0,.84,-.18),(.50,.33,.38)),.03);return q+.010*np.abs(np.sin(np.hypot(P[...,0],(P[...,1]-.84)*1.4)*52))
v,f=sdf(gorge,(-.70,.36,-.80),(.70,1.34,.0),.026,.6);ad((Q(v),f),'chair',None,.9,o='tete')
v,f=ball(.17,20,12,(1.35,.95,.40));ad((Q(v+A([0,.86,-.38])),f),'feu',o='tete')
# langue : un tapis rouge
C=crv([(0,.70,-.45),(0,.66,-.10),(0,.50,.30),(.02,.22,.62),(.05,-.10,.74),(.02,-.34,.70)],30);ZL=[-.45,-.10,.35,.85,1.35,1.85]
C=A([(0,.60,z) for z in np.linspace(-.45,2.25,40)])
def wl(P,W,ix):
    z=(P-Q([(0,0,0)])[0])[:,2];q=np.clip(np.interp(z,ZL,range(6)),0,5);i0=np.minimum(q.astype(int),5);i1=np.minimum(i0+1,5);f_=ss(0,1,q-i0)
    for k in range(6):W[:,ix['lan%d'%k]]+=(i0==k)*(1-f_)+(i1==k)*f_
EX+=[('lan%d'%k,'tete' if k==0 else 'lan%d'%(k-1),Q([(0,.60,z)])[0]) for k,z in enumerate(ZL)]
v,f=sweep(C,[.17]*38+[.17,.17],.012,shape=SQ,up=(0,1,0));ad((Q(v),f),'rouge',o=wl)
for i in range(9):
    v,f=box(.018,.012,.10,.002);ad((Q(v+A([(-.10+.025*i),.60,2.30])),f),'or',o='lan5')
for s in(1,-1):v,f=sweep(C+A([s*.150,.012,0]),.014,.006,shape=SQ,up=(0,1,0));ad((Q(v),f),'or',o=wl)
# joues de colonnes entre les deux mâchoires, et nuque
for s in(1,-1):
    v,f=sweep(crv([(s*W*.86,.98,-.34),(s*W*.95,.74,-.42),(s*W*.86,.46,-.36)],12),.10,.09,10);ad((Q(v),f),'mur',o='tete')
v,f=box(W*1.5,.72,.02,0);ad((Q(v+A([0,.86,-.41])),f),'chair',None,.5,o='tete')
v,f=box(W*1.7,.66,.40,.02);ad((Q(v+A([0,.86,-.62])),f),'mur',o='tete')
# deux bras de cariatide, arrachés au portique : ils agrippent le sol et tirent tout le reste
arm=sum(b.lk[k] for k in('lowerarm01','wrist','finger','upperarm01'))
for e,s_ in(('L',1),('R',-1)):
    a_,c_,w_,h_=b.J['upperarm01.'+e],b.J['lowerarm01.'+e],b.J['wrist.'+e],b.hand[e]['c'];m_=(arm>.5)&(np.sign(b.V[:,0])==s_);v,f=b.region(m_,.004,[sub(1)]);E=1.75
    P0=A([s_*.62,.92,-.62])
    # le bras au repos pend droit : on l'aligne sur -Y, le coude un peu ouvert
    d0=nz(w_-a_);ax=nz(np.cross(d0,A([0,-1,0])));an=math.degrees(math.acos(np.clip(d0@A([0,-1,0]),-1,1)));tr_=lambda P:rot((np.asarray(P)-a_),ax,an)*E+P0
    v2=tr_(v);cu,po=tr_([c_])[0],tr_([w_])[0]
    def wb(P,W,ix,e=e,cu=cu,po=po,a=P0):
        t=(a[1]-P[:,1]);tc=a[1]-cu[1];tp=a[1]-po[1];k1=ss(tc-.10,tc+.10,t);k2=ss(tp-.06,tp+.06,t);W[:,ix['ca%s1'%e]]=1-k1;W[:,ix['ca%s2'%e]]=k1*(1-k2);W[:,ix['ca%s3'%e]]=k2
    b.add(Q(v2),f,'marbre',wb,1,45);qd=lambda p:Q([p])[0]
    EX+=[('ca%s1'%e,'tete',qd(P0)),('ca%s2'%e,'ca%s1'%e,qd(cu)),('ca%s3'%e,'ca%s2'%e,qd(po))]
    # bracelets d'or, fers brisés, épaule de ruine
    for p,rr in((P0+(cu-P0)*.45,.105),(cu+(po-cu)*.72,.075)):
        w2,g=lathe([(rr,-.035),(rr*1.12,-.03),(rr*1.12,.03),(rr,.035)],16);b.add(Q(w2+p),g,'or',wb,1,40)
    w2,g=ball(.17,14,9);b.add(Q(w2+P0),g,'mur','ca%s1'%e,1,40)
M_=dict(marbre=dict(c='#e4d8bd',r=.9,k='tissu',ds=True),mur=dict(c='#b9a583',r=.95,k='tissu'),bleu=dict(c='#24558f',r=.8,k='tissu'),rouge=dict(c='#a8232a',r=.8,k='tissu',ds=True),tuile=dict(c='#a4452f',r=.9,k='tissu'),tuile2=dict(c='#c4603f',r=.9,k='tissu'),fond=dict(c='#1c3f70',r=.9,k='tissu'),ivoire=dict(c='#f4ecd8',r=.7),noir=dict(c='#0c0a0c',r=.8),chair=dict(c='#4a1518',r=.9,k='tissu',ds=True),terre=dict(c='#6c675f',r=.95),or_=0,feu=dict(c='#ff7a1e',r=1,ao=0),feu2=dict(c='#ffd65a',r=1,ao=0));del M_['or_'];M_['or']=dict(c='#e0a632',r=.4,k='metal',m=.6)
ord_={n:i for i,(n,_,_) in enumerate(EX)}
F_=[];vu=set(b.names)
while len(F_)<len(EX):
    for q in EX:
        if q[0] not in vu and q[1] in vu:F_.append(q);vu.add(q[0])
# le squelette humain n'a plus d'usage : seule la racine reste
b.names=['root'];b.parent=[-1];b.head=[A([0,0,0.])];b.W=np.ones((len(b.V),1))
for p in b.parts:
    if p[3]=='auto':p[3]='root'
b.export('/home/claude/perso/out/temple.glb',M_,F_,dict(N=N,L=L))
