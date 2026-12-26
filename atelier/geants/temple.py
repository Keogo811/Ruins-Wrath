# Le Temple qui rampe : un temple peint, long comme une rue. Les colonnes sont des pattes, la façade est une gueule.
import sys;sys.path.insert(0,'/home/claude/perso')
from corps import *
b=homme();b.parts=[];R=np.random.RandomState(5)
def ad(vf,m,T=None,col=1.,cr=35):
    v=np.asarray(vf[0]);b.add(T(v) if T else v,vf[1],m,'root',col,cr)
def colonne(H,r,rompu=0,n=20):
    """Colonne cannelée debout, base en y=0 ; rend [(VF, matière)]."""
    pr=[];K=14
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
    """Une patte : fût incliné, genou de tambours, pied de colonne plus fin."""
    g=[];hx=s*.30;kx=s*(.62+.05*lev);ky=.40+.30*lev;kz=av*.10;fx=s*(.70+.04*R.rand());fy=.0 if lev<.05 else .30*lev;fz=av*.22+.05*R.normal()
    a,k,f=A([hx,.80,0]),A([kx,ky,kz]),A([fx,fy,fz])
    for p,q,rr in((a,k,r),(f,k,r*.80)):
        L=np.linalg.norm(q-p);
        for vf,m in colonne(L*.94,rr):
            g.append(((place(vf[0],p,y=q-p),vf[1]),m))
    v,f2=ball(r*1.45,22,15);g.append(((v+k,f2),'marbre'));v,f2=torus(r*1.50,r*.22,18,6);g.append(((place(v,k,y=(0,0,1)),f2),'or'))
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
# l'échine : sort de terre, serpente, se dresse
K=crv([(2.6,-.55,-4.6),(2.3,.10,-3.9),(1.2,.0,-3.1),(-.4,.0,-2.6),(-1.5,.0,-1.7),(-1.35,.02,-.6),(-.35,.18,.05),(.05,.75,.62),(.0,1.22,1.18),(.0,1.36,1.80)],400);D_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))];N=17
at=lambda s:A([np.interp(s,D_,K[:,j]) for j in range(3)]);Lt=D_[-1];L=Lt/N
for i in range(N):
    s0=(i+.5)*L;p=at(s0);t=nz(at(min(Lt,s0+.12))-at(max(0,s0-.12)));k=i/(N-1);ech=.62+.42*min(1,k*1.6);w=.40*ech/1.0;up=nz(A([0,1,0])-t*t[1]);
    T=lambda v,p=p,t=t,up=up:place(v,p,y=up,z=t)
    for vf,m in travee(L,w,ech,i,.12+.25*(i<4)):ad(vf,m,T,col=.94+.06*R.rand())
    if p[1]<.55 and i>0:
        for s in(1,-1):
            lev=max(0,math.sin(i*1.35+(0 if s>0 else math.pi)))**2*.9
            if p[1]>.12:lev=max(lev,.5)
            for vf,m in patte_(s,.8,.052*ech,lev,math.sin(i*1.35+(0 if s>0 else math.pi)+1.2)):ad(vf,m,lambda v,T=T,e=ech:T(v*A([e,e,e])))
    elif i>0:
        for s in(1,-1):   # pattes repliées contre le poitrail, comme une mante
            for vf,m in patte_(s,.8,.050*ech,1.0,1.6):ad(vf,m,lambda v,T=T,e=ech:T(v*A([e,e,e])))
v,f=sweep(np.stack([at(q)+nz(A([0,1,0]))*.55 for q in np.linspace(L*1.0,Lt,90)]),np.linspace(.20,.40,90),np.linspace(.18,.34,90),12);ad((v,f),'chair',None,.8)
# ---------------- la tête : façade, gueule ouverte
hp=at(Lt);t=nz(A([0,-.20,1]));up=nz(A([0,1,.20]));Q=lambda v,o=(0,0,0):place(np.asarray(v)+A(o),hp+t*.10-up*.86,y=up,z=t)
def Qr(v,d,piv):return Q(rot(np.asarray(v)-A(piv),(1,0,0),d)+A(piv))
W=.66;pv=(0,.86,-.30);OUV=-17   # mâchoire haute relevée
H_=lambda vf,m,c=1.:ad((Qr(vf[0],OUV,pv),vf[1]),m,None,c)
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
B_=lambda vf,m,c=1.:ad((Qr(vf[0],22,(0,.55,-.42)),vf[1]),m,None,c)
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
v,f=sdf(gorge,(-.70,.36,-.80),(.70,1.34,.0),.022,.6);ad((Q(v),f),'chair',None,.9)
v,f=ball(.17,20,12,(1.25,.85,.35));ad((Q(v+A([0,.86,-.40])),f),'feu')
# langue : un tapis rouge
C=crv([(0,.70,-.45),(0,.66,-.10),(0,.50,.30),(.02,.22,.62),(.05,-.10,.74),(.02,-.34,.70)],30);v,f=sweep(C,[.17]*28+[.17,.17],.012,shape=SQ,up=(0,1,.3));ad((Q(v),f),'rouge')
for s in(1,-1):v,f=sweep(C+A([s*.150,.0,0])+A([0,.004,.012]),.014,.012,shape=SQ,up=(0,1,.3));ad((Q(v),f),'or')
# joues de colonnes entre les deux mâchoires, et nuque
for s in(1,-1):
    v,f=sweep(crv([(s*W*.86,.98,-.34),(s*W*.95,.74,-.42),(s*W*.86,.46,-.36)],12),.10,.09,10);ad((Q(v),f),'mur')
v,f=box(W*1.5,.72,.02,0);ad((Q(v+A([0,.86,-.41])),f),'chair',None,.5)
v,f=box(W*1.7,.66,.40,.02);ad((Q(v+A([0,.86,-.62])),f),'mur')
# terre éventrée là où il sort
for i in range(60):
    a=R.uniform(0,6.3);r=R.uniform(.35,.85);h=R.uniform(.05,.20);v,f=ball(h,7,5,(1,R.uniform(.5,1),R.uniform(.6,1.2)));ad((rot(v,(0,1,0),R.uniform(0,360))+A([2.35+r*math.cos(a),h*.25,-4.0+r*1.2*math.sin(a)]),f),'terre',None,.9,20)
M_=dict(marbre=dict(c='#e4d8bd',r=.9,k='tissu',ds=True),mur=dict(c='#b9a583',r=.95,k='tissu'),bleu=dict(c='#24558f',r=.8,k='tissu'),rouge=dict(c='#a8232a',r=.8,k='tissu',ds=True),tuile=dict(c='#a4452f',r=.9,k='tissu'),tuile2=dict(c='#c4603f',r=.9,k='tissu'),fond=dict(c='#1c3f70',r=.9,k='tissu'),ivoire=dict(c='#f4ecd8',r=.7),noir=dict(c='#0c0a0c',r=.8),chair=dict(c='#4a1518',r=.9,k='tissu',ds=True),terre=dict(c='#6c675f',r=.95),or_=0,feu=dict(c='#ff7a1e',r=1,ao=0),feu2=dict(c='#ffd65a',r=1,ao=0));del M_['or_'];M_['or']=dict(c='#e0a632',r=.4,k='metal',m=.6)
b.export('/home/claude/perso/out/g-temple.glb',M_)
