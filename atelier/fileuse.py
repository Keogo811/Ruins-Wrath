# La Fileuse : une veuve de marbre noir sans jambes. Son corps finit en fuseau, son visage est sous le voile, des fils rouges partent de ses doigts.
from kit import *
from corps import *
R=np.random.default_rng(5);b=femme();J=b.J;hc=b.hc;l=b.lk;yb=J['root'][1]+.07;yn=J['neck01'][1]
tr=sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))
# buste corseté, bras gantés jusqu'à l'épaule
V,F=b.region((l['head']<.4)&(b.V[:,1]>yb-.10)&(l['finger']<.4),.002,[sub(1)]);V,F=bl(V,F,[dec(.30)]);b.add(V,F,'marbre','auto',1,55)
V,F=b.region((tr>.55)&(b.V[:,1]<yn-.10)&(b.V[:,1]>yb-.04),.010,[sub(1),sol(.004)],lambda V:.0022*np.sin(np.arctan2(V[:,0],V[:,2])*30));V,F=bl(V,F,[dec(.4)]);b.add(V,F,'soie','auto',1,50)
def surf(x,y,s=1,e=.012):
    h=b.bvh.ray_cast(Vector((x,y,.5*s)),Vector((0,0,-s)));return A(h[0])+A([0,0,e*s]) if h[0] else A([x,y,.05*s])
# laçage rouge sur le devant du corset
for i in range(7):
    y=yb+.03+i*.030
    for s in(1,-1):
        P=[surf(s*(.030-.060*t),y+.030*t,1,.0175) for t in np.linspace(0,1,6)];V,F=sweep(P,.0030,.0030,5);b.add(V,F,'fil','spine03' if i>3 else 'spine05',1,70)
# fuseau : la robe se resserre sous les hanches, s'ouvre, puis finit en pointe
pr=[(.142,.02),(.170,-.06),(.215,-.18),(.262,-.32),(.250,-.40),(.170,-.47),(.112,-.52),(.108,-.60),(.170,-.66),(.186,-.69),(.160,-.73),(.092,-.80),(.066,-.92),(.043,-1.08),(.022,-1.24),(.004,-1.40)]
wq=lambda P,W,ix:W.__setitem__((slice(None),ix['root']),1.)
rr=np.interp;ys=np.linspace(-.02,1.40,72);rs=gaussian_filter(np.interp(ys,[-y for _,y in pr],[r for r,_ in pr]),1.1);n=80;G=[];F=[]
for j,(y,r) in enumerate(zip(ys,rs)):
    for i in range(n):
        a=2*math.pi*i/n+.9*y;pl=.016*min(1,max(0,y)*3.2)*(math.sin(a*13+3*y)+.4*math.sin(a*21))*(1-ss(.44,.52,y)+.3*ss(.78,.90,y));G.append((math.sin(a)*(r+pl)*1.05,yb-y,math.cos(a)*(r+pl)*.94+.010))
for j in range(len(ys)-1):
    for i in range(n):k=(i+1)%n;F.append((j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k))
b.add(A(G),F,'marbre',wq,1,55)
# le fil rouge enroulé au creux du fuseau, et un tour qui se défait
P=[];N=16
for t in np.linspace(0,1,N*22):
    a=2*math.pi*N*t;y=.518+.088*t;r=np.interp(y,ys,rs)+.006+.004*math.sin(t*40);P.append((math.sin(a)*r*1.05,yb-y,math.cos(a)*r*.94+.010))
V,F=sweep(P,.0052,.0045,5);b.add(V,F,'fil','root',1,70)
for q in range(3):
    a0=q*2.1+.5;P=[(math.sin(a0+t*(2.2+q*.4))*(np.interp(.62,ys,rs)+.02+.13*t**1.4),yb-.60-.24*t-.10*math.sin(t*3.1+q),math.cos(a0+t*(2.2+q*.4))*(np.interp(.62,ys,rs)+.02+.12*t**1.4)) for t in np.linspace(0,1,18)];V,F=sweep(crv(P,26),.0030,.0030,5);b.add(V,F,'fil','root',1,70)
# anneaux d'or du fuseau, pointe d'or
for y,e,h in((.0,.012,.016),(.505,.012,.014),(.622,.012,.014),(.80,.010,.020),(.94,.006,.009),(1.10,.006,.007)):
    r=np.interp(y,ys,rs)+e;v,F=torus(1.,h/2/r,40,6);b.add(A(v)*A([r*1.05,r,r*.94])+A([0,yb-y,.010]),F,'or','root',1,60)
v,F=lathe([(.028,.02),(.030,.0),(.012,-.05),(.016,-.07),(.005,-.13),(.001,-.22)],12);b.add(v+A([0,yb-1.27,.010]),F,'or','root',1,40)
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
M_=dict(marbre=dict(c='#1b1922',r=.3,k='laque',aok=.5),soie=dict(c='#3a1420',r=.8,k='tissu',ds=True),voile=dict(c='#24212c',r=.9,k='tissu',ds=True),fil=dict(c='#e01020',r=.5,e=[1.,.05,.05],ao=0),**{'or':dict(c='#e8b04a',r=.3,m=.6,k='metal',ao=0)})
if __name__=='__main__':b.export('out/fileuse.glb',M_)
