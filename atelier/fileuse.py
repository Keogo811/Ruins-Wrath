# La Fileuse : une veuve de marbre noir perchée sur deux aiguilles, comme une danseuse sur ses pointes. Son visage est sous le voile, des fils rouges partent de ses doigts.
from kit import *
from corps import *
R=np.random.default_rng(5);b=femme();J=b.J;hc=b.hc;l=b.lk;yb=J['root'][1]+.07;yn=J['neck01'][1]
tr=sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))
# buste corseté, bras gantés jusqu'à l'épaule
V,F=b.region((l['head']<.4)&(b.V[:,1]>yb-.06)&(l['finger']<.4),.002,[sub(1)]);V,F=bl(V,F,[dec(.30)]);b.add(V,F,'marbre','auto',1,55)
V,F=b.region((tr>.55)&(b.V[:,1]<yn-.10)&(b.V[:,1]>yb-.04),.010,[sub(1),sol(.004)],lambda V:.0022*np.sin(np.arctan2(V[:,0],V[:,2])*30));V,F=bl(V,F,[dec(.4)]);b.add(V,F,'soie','auto',1,50)
def surf(x,y,s=1,e=.012):
    h=b.bvh.ray_cast(Vector((x,y,.5*s)),Vector((0,0,-s)));return A(h[0])+A([0,0,e*s]) if h[0] else A([x,y,.05*s])
# laçage rouge sur le devant du corset
for i in range(7):
    y=yb+.03+i*.030
    for s in(1,-1):
        P=[surf(s*(.030-.060*t),y+.030*t,1,.0175) for t in np.linspace(0,1,6)];V,F=sweep(P,.0030,.0030,5);b.add(V,F,'fil','spine03' if i>3 else 'spine05',1,70)
# les jambes : deux longues jambes de marbre, perchées sur des aiguilles. Elle ne pose jamais le pied
EX=robe_os(yb,.80)
for e in 'LR':
    V,F=b.region((l['upperleg01']+l['lowerleg01']>.30)&(l['foot']<.80)&(b.V[:,0]*(1 if e=='L' else -1)>.0),.0035,[sub(1)]);V,F=bl(V,F,[dec(.34)]);b.add(V,F,'marbre','auto',1,60)
V,F=b.region((b.V[:,1]<yb-.02)&(b.V[:,1]>J['upperleg01.L'][1]-.075)&(tr>.25),.0045,[sub(1)]);V,F=bl(V,F,[dec(.34)]);b.add(V,F,'soie','auto',1,60)
sol_=b.V[:,1].min();PT=[]
for s,e in((1,'L'),(-1,'R')):
    c=J['foot.'+e];h0=c[1]-sol_;pd='foot.'+e
    # chausson pointu : le cou-de-pied se cambre, puis tout descend droit
    ax=[c+A([0,.095,-.014]),c+A([0,.030,.004]),c+A([0,-.020,.030]),c+A([0,-.070,.036]),c+A([0,-.115,.026]),c+A([0,-.150,.018])]
    V,F=sweep(crv(ax,22),np.interp(np.linspace(0,1,22),[0,.2,.45,.7,.9,1],[.031,.031,.033,.029,.020,.012]),np.interp(np.linspace(0,1,22),[0,.2,.45,.7,.9,1],[.035,.036,.038,.032,.021,.012]),14,up=(0,0,1));b.add(V,F,'marbre',pd,1,60)
    t=ax[-1];V,F=lathe([(.003,.030),(.0185,.026),(.0205,.012),(.016,.002),(.0105,-.012),(.0085,-.05),(.0060,-.13),(.0030,-.19),(.0006,-.235)],14);b.add(V+t,F,'or',pd,1,45);PT.append(t[1]-.235-sol_)
    v,F=torus(.0375,.0042,24,6);b.add(v+c+A([0,.072,-.012]),F,'or',pd,1,60)
    # le fil rouge monte en croix le long du mollet et se noue sous le genou, comme des rubans de danseuse
    g=J['lowerleg01.'+e];C0=c+A([0,.085,-.008]);
    for q in(0,1):
        P=[]
        for u in np.linspace(0,1,70):
            y=C0[1]+(g[1]-.055-C0[1])*u;a=(1 if q else -1)*(u*2.15*2*math.pi)+math.pi/2*0;m=C0*(1-u)+(g+A([0,-.055,0]))*u;d=A([math.sin(a),0,math.cos(a)]);o=A([m[0],y,m[2]]);h=b.bvh.ray_cast(Vector(o+d*.16),Vector(-d),.16);r=(A(h[0])-o)@d if h[0] else .045;P.append(o+d*(max(.02,r)+.0065))
        V,F=sweep(P,.0046,.0030,5);b.add(V,F,'fil','auto' if 0 else 'lowerleg01.'+e,1,70)
    # jarretière : anneau d'or et trois tours de fil à la cuisse
    hj=J['upperleg01.'+e];kj=J['lowerleg01.'+e]
    for u,m_,r_ in((.40,'or',.0050),(.43,'fil',.0036),(.445,'fil',.0036),(.46,'fil',.0036)):
        o=hj*(1-u)+kj*u;P=[]
        for a in np.linspace(0,2*math.pi,34):
            d=A([math.sin(a),0,math.cos(a)]);h=b.bvh.ray_cast(Vector(o+d*.20),Vector(-d),.20);r=(A(h[0])-o)@d if h[0] else .07;P.append(r)
        rm=np.median(P)*1.12;P=gaussian_filter(np.minimum(A(P[:-1]),rm),1.2,mode='wrap');P=[o+A([math.sin(a),0,math.cos(a)])*(r+.0050) for a,r in zip(np.linspace(0,2*math.pi,34),np.r_[P,P[0]])]
        V,F=sweep(P,r_,r_,6);b.add(V,F,m_,'upperleg01.'+e,1,60)
print('aiguilles',PT)
# ceinture, puis la robe : ouverte devant, quatre couches de pétales déchirés qui s'allongent vers l'arrière
at=anneau(b,yb+.004,.012,.040,.006,'marbre','root',cz=.012);anneau(b,yb+.026,.0185,.008,.0045,'or','root',cz=.012);anneau(b,yb-.018,.0185,.008,.0045,'or','root',cz=.012)
wj=jupe(b,yb,.80,.62,.045,cz=.0)
def petale(ac,la,L,ev0,bomb,mat,seed,lis=True,bout=1.5):
    """Un pétale long, pointu, au bord déchiré ; il s'évase puis retombe."""
    r=np.random.RandomState(seed);n=20;m=22;G=[];F=[];de=gaussian_filter(r.randn(n+1),1.1)*.028
    for i in range(n+1):
        u=i/n*2-1
        for j in range(m+1):
            q=j/m;w=la/2*(1-.10*q)*(1-max(0,(q-.42)/.58)**bout*.96);a=ac+u*w;p,d=at(a);l=L*(1-.10*abs(u))+de[i]*q
            G.append(p+d*(.004+ev0*q**.85*1.0-bomb*.42*q**2.6+.010*math.sin(u*7+seed)*q**.6+.004*math.sin(u*17)*q)+A([0,-.006-q*l,-.05*q*q*(1 if math.cos(math.radians(ac))<0 else 0)]))
    for i in range(n):
        for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
    v,f=bl(G,F,[sol(.0028)]);b.add(v,f,mat,wj,1,75)
    if lis:
        bd=[G[j] for j in range(m+1)]+[G[i*(m+1)+m] for i in range(1,n)]+[G[n*(m+1)+j] for j in range(m,-1,-1)];V,F=sweep(bd,.0030,n=5);b.add(V,F,'fil',wj,1,70)
# dessous sombre et rouge, long derrière
for k,(ac,la,L,ev,bo,mt,li) in enumerate((
    (180,74,1.02,.36,.34,'soie',0),(142,60,.98,.34,.30,'soie',0),(-142,60,.98,.34,.30,'soie',0),(104,54,.84,.30,.26,'soie',0),(-104,54,.84,.30,.26,'soie',0),
    (162,56,.92,.40,.34,'marbre_s',1),(-162,56,.92,.40,.34,'marbre_s',1),(122,54,.82,.37,.30,'marbre_s',1),(-122,54,.82,.37,.30,'marbre_s',1),(84,46,.62,.31,.22,'marbre_s',1),(-84,46,.62,.31,.22,'marbre_s',1),
    (0,46,.74,.10,.04,'soie',0),(0,40,.66,.115,.05,'marbre_s',1),(26,26,.34,.12,.06,'marbre_s',1),(-26,26,.34,.12,.06,'marbre_s',1),(180,60,.44,.33,.20,'marbre_s',1),(136,52,.40,.31,.18,'marbre_s',1),(-136,52,.40,.31,.18,'marbre_s',1),(96,46,.34,.27,.16,'marbre_s',1),(-96,46,.34,.27,.16,'marbre_s',1),(60,38,.27,.20,.12,'marbre_s',1),(-60,38,.27,.20,.12,'marbre_s',1))):petale(ac,la,L,ev,bo,mt,k+3,li)
# une chaînette d'or et des bobines pendent aux hanches
for s in(1,-1):
    p,n=at(s*72);q,_=at(s*28);P=[p+n*.012,(p+q)/2+n*.03+A([0,-.085,.01]),q+_*.012];V,F=sweep(crv(P,16),.0030,.0030,5);b.add(V,F,'or','root',1,60)
    for k in range(2):
        p,n=at(s*(40+17*k));o=p+n*.028+A([0,-.055-.03*k,0]);v,F=lathe([(.002,.030),(.013,.028),(.013,.022),(.008,.019),(.008,-.019),(.013,-.022),(.013,-.028),(.002,-.030)],12);b.add(v+o,F,'or','root',1,40);v,F=lathe([(.0085,.018),(.0125,.012),(.0130,0),(.0125,-.012),(.0085,-.018)],12);b.add(v+o,F,'fil','root',1,60)
        V,F=sweep([p+n*.010,p+n*.022+A([0,-.018,0]),o+A([0,.030,0])],.0018,n=4);b.add(V,F,'or','root',1,60)
# mains : gants ; de longues aiguilles prolongent les doigts
for s,e in((1,'L'),(-1,'R')):
    V,F=b.region((l['finger']+l['wrist'])*(b.V[:,0]*s>0)>.35,.0022,[]);b.add(V,F,'marbre','auto',1,55)
    for i in range(2,6):
        t=b.T[f'finger{i}-3.{e}'];q=J[f'finger{i}-3.{e}'];d=nz(t-q);V,F=sweep([q+d*.010,t,t+d*.07,t+d*(.20-.02*abs(i-3))],[.0085,.0075,.0048,.0006],n=6,up=(0,1,.1));b.add(V,F,'or',f'finger{i}-3.{e}',1,50)
    a,c,d=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e]
    # manche en pétale noir qui pend du coude
    ax=nz(d-c);dn=A([0,-1.,0]);dn=nz(dn-ax*(dn@ax));sd=np.cross(ax,dn);G=[];F=[]
    for i in range(19):
        g=(i/18-.5)*2*math.pi*.86
        for j in range(9):
            t=j/8;r=.043+.036*t;p=c+ax*(-.05+.27*t)+(dn*math.cos(g)+sd*math.sin(g))*r+dn*(.46*t**1.7*max(0,math.cos(g))**2.2)+A([0,0,.006*math.sin(g*7)*t]);G.append(p)
    for i in range(18):
        for j in range(8):F.append((i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1))
    V,F=bl(G,F,[sol(.003,0)]);b.add(V,F,'soie','lowerarm01.'+e,1,60)
    v,F=torus(.046,.005,22,6);b.add(place(v,c-ax*.045,y=ax),F,'or','lowerarm01.'+e,1,60)
    # épaulette : trois pétales de marbre
    for k in range(3):
        o=a+A([-s*.01,.030-.010*k,0]);dr=nz(A([s*1.,.42-.38*k,0]));G=[];m=9
        for i in range(m):
            u=(i/(m-1)-.5)*2
            for j in range(8):t=j/7;G.append(o+dr*(.03+.135*t)+A([0,0,1.])*u*.075*math.sin(min(1,t*1.35+.12)*math.pi)**.7*(1-.35*t)+A([0,1.,0])*(.030*math.sin(t*2.6)-.028*u*u))
        F=[(i*8+j,(i+1)*8+j,(i+1)*8+j+1,i*8+j+1) for i in range(m-1) for j in range(7)];V,F=bl(G,F,[sol(.005,0),bev(.001,1)]);b.add(V,F,'marbre' if k%2==0 else 'soie','clavicle.'+e,1,30);V,F=sweep([A(G[i*8+7])*1. for i in range(m)],.0022,n=5);b.add(V,F,'or','clavicle.'+e,1,70)
# le voile : du sommet du crâne à la poitrine devant, jusqu'aux hanches derrière. Rien ne se devine dessous
o=hc+A([0,.0,-.002]);G=[];F=[];n=64;m=26
for i in range(n):
    a=2*math.pi*i/n;av=.5+.5*math.cos(a);L=.215+.86*float(ss(-.15,.95,-math.cos(a)))+.02*math.sin(a*3);pli=math.sin(a*11)*.5+math.sin(a*17+1)*.35
    for j in range(m+1):
        t=j/m
        if t<.32:g=t/.32*1.62;p=o+A([math.sin(a)*math.sin(g)*.106,math.cos(g)*.128,math.cos(a)*math.sin(g)*(.128 if math.cos(a)>0 else .122)])
        else:
            q=(t-.32)/.68;r=1+(.18+.50*float(ss(0,1,-math.cos(a))))*q**1.1;ep=.085*float(ss(.08,.20,q*L))*abs(math.sin(a))**1.4*(1-.5*float(ss(.3,.8,q*L)));p=o+A([math.sin(a)*(.106*r+ep),-.006-q*L,math.cos(a)*(.128 if math.cos(a)>0 else .122)*r-(.075*q if math.cos(a)<0 else -.010*q)])+A([math.sin(a),0,math.cos(a)])*.017*pli*min(1,q*2.2)*(1+q)
        G.append(p)
for i in range(n):
    for j in range(m):k=(i+1)%n;F.append((i*(m+1)+j,i*(m+1)+j+1,k*(m+1)+j+1,k*(m+1)+j))
def wv(P,W,ix):
    k=ss(hc[1]-.10,hc[1]-.34,P[:,1]);W[:,ix['head']]=1-k;W[:,ix['spine01']]=k
V,F=weld(A(G),F);V,F=bl(V,F,[sol(.003,0)]);b.add(V,F,'voile',wv,1,75)
# liseré rouge au bas du voile
V,F=sweep([G[(i%n)*(m+1)+m] for i in range(n+1)],.0036,n=5);b.add(V,F,'fil',wv,1,70)
# l'auréole : douze aiguilles, un cercle d'or, et le fil rouge tendu entre elles comme une toile
C=hc+A([0,.045,-.150]);K=13;an=[math.radians(-118+236*i/(K-1)) for i in range(K)];dir_=lambda a:A([math.sin(a),math.cos(a),-.10*abs(math.sin(a))])
P=[C+dir_(a)*.150 for a in np.linspace(an[0],an[-1],44)];V,F=sweep(P,.0065,.0065,6,up=(0,0,1));b.add(V,F,'or','head',1,60)
for i,a in enumerate(an):
    d=dir_(a);Lg=.40+.12*(i%2==0)+.10*math.cos(a);V,F=sweep([C+d*.11,C+d*.17,C+d*(Lg-.05),C+d*Lg],[.0050,.0078,.0058,.0006],n=6,up=(0,0,1));b.add(V,F,'or','head',1,50);v,F=torus(.013,.0035,12,5);b.add(place(v,C+d*.118,y=(0,0,1)),F,'or','head',1,60)
for k,(q,sg) in enumerate(((.22,.0),(.29,1.),(.355,.0))):
    P=[]
    for i,a in enumerate(an):
        P.append(C+dir_(a)*(q+.022*(1 if (i+k)%2 else -1)))
        if i<K-1:P.append(C+dir_((a+an[i+1])/2)*(q-.012))
    V,F=sweep(P,.0026,.0026,4,up=(0,0,1));b.add(V,F,'fil','head',1,70)
# deux fils tombent de l'auréole
for s in(1,-1):
    P=[C+dir_(an[0 if s<0 else -1])*.30,A([s*.36,yn-.10,-.10]),A([s*.33,yn-.36,-.12]),A([s*.36,yn-.62,-.10])];V,F=sweep(crv(P,18),.0028,.0028,4,up=(0,0,1));b.add(V,F,'fil','spine01' if 0 else 'head',1,70);v,F=lathe([(.001,-.10),(.009,-.03),(.006,.02),(.002,.03)],8);b.add(v+P[-1],F,'or','head',1,50)
M_=dict(marbre=dict(c='#1b1922',r=.3,k='laque',aok=.5),marbre_s=dict(c='#1f1c27',r=.8,k='tissu',ds=True),soie=dict(c='#6d1322',r=.8,k='tissu',ds=True),voile=dict(c='#24212c',r=.9,k='tissu',ds=True),fil=dict(c='#e01020',r=.5,e=[1.,.05,.05],ao=0),**{'or':dict(c='#e8b04a',r=.3,m=.6,k='metal',ao=0)})
if __name__=='__main__':b.export('out/fileuse.glb',M_,EX)
