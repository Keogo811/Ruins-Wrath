# La Voilée : le visage sous un voile de marbre collé à la peau, la robe qu'elle ouvre à deux mains. Dedans, la Marée.
import sys;sys.path.insert(0,'/home/claude/perso')
from pose import *
from scipy.ndimage import gaussian_filter1d as g1
b=femme();b.parts=[];R=np.random.RandomState(8)
poser(b,{'upperarm01.L':[((0,0,1),-22),((1,0,0),-6)],'upperarm01.R':[((0,0,1),22),((1,0,0),-6)],'lowerarm01.L':[((1,0,0),-26),((0,0,1),20)],'lowerarm01.R':[((1,0,0),-26),((0,0,1),-20)],
 **{f'finger{i}-{j}.{e}':[(b.hand[e]['up'],(1 if e=='L' else -1)*-26)] for e in'LR' for i in(2,3,4,5) for j in(1,2)},'neck01':[((1,0,0),8)],'head':[((1,0,0),13),((0,0,1),7)]})
# bras et cou étirés : trop longs pour être humains
yk=b.J['neck01'][1];hc=b.hc;M_h=b.lk['head']+b.lk['neck01'];print('main',b.hand['L']['c'],b.hand['R']['c'],'cou',yk,hc)
V=b.V+A([0,.055,.012])*np.clip(ss(yk-.06,yk+.03,b.V[:,1])*np.minimum(1,M_h*1.),0,1)[:,None];b.V=V;hc=hc+A([0,.055,.012]);b.N=normals(b.V,b.F);b.tree=cKDTree(b.V);b.bvh=BVHTree.FromPolygons([tuple(v) for v in b.V],b.F)
arm=sum(b.lk[k] for k in('upperarm01','lowerarm01','wrist','finger'))
# mains et bras visibles
v,f=b.region((arm>.35),.0015,[sub(1)]);b.add(v,f,'peau','auto',1,50)
tr=[i for i,q in enumerate(b.F) if all(arm[j]<.5 for j in q)];TB=BVHTree.FromPolygons([tuple(v) for v in b.V],[b.F[i] for i in tr])
def rayon(o,d,m=.6):
    h=TB.ray_cast(Vector(o+d*m),Vector(-d));return m-h[3] if h[0] else 0.
# ---------------- le voile
NA,NY=190,112;top=b.V[:,1].max()+.004;an=np.linspace(0,2*math.pi,NA,endpoint=False);av=np.cos(an)
bas=lambda a:1.16-.05*np.cos(a)-.75*ss(.25,1,-np.cos(a))*1.0      # court devant, longue traîne derrière
Q=np.zeros((NA,NY,3));RB=np.zeros((NA,NY));Yv=np.zeros((NA,NY));ax=lambda y:A([hc[0]*ss(1.45,1.62,y),y,np.interp(y,[.4,1.0,1.35,1.55,1.70,1.9],[-.03,-.02,-.02,hc[2]-.045,hc[2]-.012,hc[2]-.012])])
hair=lambda P:0
for i,a in enumerate(an):
    d=A([math.sin(a),0,math.cos(a)]);y1=bas(a)
    for j in range(NY):
        t=j/(NY-1);y=top-(top-y1)*(t**1.05);Yv[i,j]=y;RB[i,j]=rayon(ax(y),d)
# cheveux relevés : un volume arrière que le voile épouse
for i,a in enumerate(an):
    for j in range(NY):
        y=Yv[i,j];k=max(0,-math.cos(a));RB[i,j]=max(RB[i,j],(.105+.055*k**2*math.exp(-((y-hc[1]-.03)/.075)**2))*math.sqrt(max(0,1-((y-hc[1]-.02)/.125)**2)) if abs(y-hc[1]-.02)<.125 else 0)
RB=gaussian_filter(RB,(1.0,.8),mode=('wrap','nearest'));RH=np.zeros_like(RB);RH[:,0]=RB[:,0]+.004
for j in range(1,NY):
    dy=Yv[:,j-1]-Yv[:,j];vis=ss(.35,.80,av)*ss(hc[1]-.135,hc[1]-.10,Yv[:,j]);cl=.03+3.2*vis
    RH[:,j]=np.maximum(RB[:,j]+.0045,RH[:,j-1]-cl*dy+(.10*dy*(1-vis)))
RH=gaussian_filter(RH,(1.1,.7),mode=('wrap','nearest'));gap=np.clip(RH-RB,0,.3);ph=R.uniform(0,6.3,8)
for i,a in enumerate(an):
    d=A([math.sin(a),0,math.cos(a)])
    for j in range(NY):
        y=Yv[i,j];dn=top-y;am=.0012+.20*min(.16,gap[i,j])+.020*ss(.30,.70,dn)
        w=a+.10*math.sin(dn*5+ph[0])+.05*math.sin(dn*11+a*2);fo=(1-abs(math.sin(w*8.5+ph[1])))**1.6*1.2+.55*(1-abs(math.sin(w*14+ph[2])))**1.6-.62
        # plis fins tirés en travers du visage
        fx=.0016*math.sin((y*1.0+math.sin(a)*.10)*150+3*math.sin(a*3))*ss(.2,.9,math.cos(a))*ss(hc[1]-.15,hc[1]-.05,y)*(1-ss(hc[1]+.05,hc[1]+.12,y))
        Q[i,j]=ax(y)+d*(RH[i,j]+am*fo+fx)
Q[:,0]=Q[:,0].mean(0)+(Q[:,0]-Q[:,0].mean(0))*.4
for i,a in enumerate(an):Q[i,-1,1]+=.018*math.sin(a*9+1)+.010*math.sin(a*17);Q[i,-2,1]+=.010*math.sin(a*9+1)
Vv=Q.reshape(-1,3);Fv=[(i*NY+j,i*NY+j+1,((i+1)%NA)*NY+j+1,((i+1)%NA)*NY+j) for i in range(NA) for j in range(NY-1)]+[tuple(i*NY for i in range(NA-1,-1,-1))]
def wvoile(P,W,ix):
    d,q=b.tree.query(P,k=5);w=1/(d+.006)**2;w/=w.sum(1,keepdims=True);U_=b.W.copy();
    for n in b.names:
        if any(n.startswith(k) for k in('upperarm','lowerarm','wrist','finger','upperleg','lowerleg','foot')):U_[:,b.idx[n]]=0
    X=(U_[q]*w[...,None]).sum(1);W[:,:len(b.names)]=X;W[:,ix['root']]+=1e-4+np.clip(1-X.sum(1),0,1);k=ss(1.30,.85,P[:,1]);W*=(1-k)[:,None];W[:,ix['traine']]+=k*ss(.0,-.18,P[:,2]);W[:,ix['root']]+=k*(1-ss(.0,-.18,P[:,2]))
v,f=bl(Vv,Fv,[sol(.007,-1)]);b.add(v,f,'voile',wvoile,1,70)
# ---------------- la robe : corsage, ceinture, jupe ouverte
yb=1.00;m_=(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01','clavicle.L','clavicle.R'))>.5)&(b.V[:,1]>yb-.10)
v,f=b.region(m_,.010,[sub(1),sol(.004)],lambda V:.0040*np.sin(V[:,0]*135+4*noise(V,5))+.002*noise(V,18));b.add(v,f,'robe','auto',1,60)
hl,hr=b.hand['L']['c'],b.hand['R']['c'];NU,NV=250,46;S_=np.zeros((NU,NV,3));go=.30
for i in range(NU):
    u=i/(NU-1);a=go+(2*math.pi-2*go)*u;d=A([math.sin(a),0,math.cos(a)]);r0=rayon(A([0,yb,-.01]),d)+.016
    e=min(u,1-u);w=ss(.17,.0,e)**1.3;H=hl if u<.5 else hr
    fo=(1-abs(math.sin(a*11+.6*math.sin(a*3))))**1.5*1.3+.5*(1-abs(math.sin(a*19+1)))**1.5-.7
    for j in range(NV):
        q=j/(NV-1);r=r0+.075*q+.42*q**1.45*(1-.18*math.cos(a));p=A([0,yb*(1-q)+.004,-.01-.24*q*q*max(0,-math.cos(a))])+d*(r+fo*(.006+.060*q**.85))
        S_[i,j]=p
PW=np.zeros((NU,NV));E0,E1=S_[0].copy(),S_[-1].copy();jt=int(.42*NV)
for i in range(NU):
    u=i/(NU-1);e=min(u,1-u);w=ss(.19,.0,e)**1.25;H,E=(hl,E0) if u<.5 else (hr,E1);D=H+A([0,-.012,.010])-E[jt]
    for j in range(NV):
        q=j/(NV-1);k=ss(.0,.42,q)*(1-.55*ss(.42,1,q));PW[i,j]=min(1,w*k*1.05);S_[i,j]+=D*w*k+A([0,0,.012*math.sin(q*24+u*90)*w*q])
S_[:,:,1]=np.maximum(S_[:,:,1],.004)
TS=cKDTree(S_.reshape(-1,3));PWf=PW.ravel();GAU=(np.arange(NU*NV)//NV)<NU//2
def wrobe(P,W,ix):
    d,q=TS.query(P,k=4);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);k=(PWf[q]*w).sum(1);l=(GAU[q]*w).sum(1);W[:,ix['wrist.L']]=k*l;W[:,ix['wrist.R']]=k*(1-l);t=ss(.75,.10,P[:,1])*ss(-.12,-.40,P[:,2]);W[:,ix['traine']]=(1-k)*t;W[:,ix['root']]=(1-k)*(1-t)
v,f=bl(S_.reshape(-1,3),[(i*NV+j,i*NV+j+1,(i+1)*NV+j+1,(i+1)*NV+j) for i in range(NU-1) for j in range(NV-1)],[sol(.009,-1)]);b.add(v,f,'robe',wrobe,1,75)
P=[]
for a in np.linspace(0,2*math.pi,61)[:-1]:d=A([math.sin(a),0,math.cos(a)]);P.append(A([0,yb+.004,-.01])+d*(rayon(A([0,yb,-.01]),d)+.040))
P=np.r_[P,P[:1]];v,f=sweep(P,.024,.012,8,up=nz(A(P)-A([0,yb,-.01])));b.add(v,f,'or','root')
# ---------------- ce qu'elle cache
Nn=np.cross(np.gradient(S_,axis=0),np.gradient(S_,axis=1));Nn/=np.linalg.norm(Nn,axis=2,keepdims=True)+1e-9;Nn=np.stack([gaussian_filter(Nn[:,:,k],(3,1)) for k in range(3)],2);sg=np.sign((Nn[NU//2,NV//2]*A([0,0,-1])).sum());In=S_-Nn*sg*.034
v,f=In.reshape(-1,3),[(i*NV+j,(i+1)*NV+j,(i+1)*NV+j+1,i*NV+j+1) for i in range(NU-1) for j in range(NV-1)];b.add(v,f,'noir',wrobe,1,80);fond=BVHTree.FromPolygons([tuple(q) for q in v],f)
W_=lambda y:.035+.40*(1-y/yb)**.9
def oeil_(p,r):
    h=fond.ray_cast(Vector((p[0],p[1],.05)),Vector((0,0,-1)))
    if h[0] is None:return
    q=A(h[0])+A([0,0,.012]);
    for s in(1,-1):v,f=ball(r,8,6,(1,.8,.5));b.add(v+q+A([s*r*1.6,0,0]),f,'blanc',wrobe,1,60)
for i in range(170):
    y=.04+.78*R.rand()**1.3;oeil_((R.uniform(-1,1)*W_(y),y),R.uniform(.0035,.0090))
IB=[0]
def bras_noir(p,d,L,r):
    IB[0]+=1;os_n='nuee%d'%(IB[0]%3)
    p=A(p,float);d=nz(A(d,float));C=[p-d*.10,p,p+d*L*.45+A([0,.05*R.normal(),0]),p+d*L+A([R.normal()*.03,-.08*L,0])];C=crv(C,14);v,f=sweep(C,np.linspace(r,r*.55,14),None,7);b.add(v,f,'noir',os_n,1,70);q=C[-1];dd=nz(C[-1]-C[-3])
    for k in np.linspace(-1,1,5):
        s=nz(np.cross(dd,A([0,1,0])));w=nz(dd+s*k*.75+A([0,-.25+.2*R.rand(),0]));v,f=sweep([q-dd*.01,q+w*r*2.0,q+w*r*3.6+A([0,-r*.9,0])],[r*.34,r*.28,r*.05],None,5);b.add(v,f,'noir',os_n,1,70)
for i in range(64):
    y=R.uniform(.03,.62);x=R.uniform(-1,1)*W_(y);h=fond.ray_cast(Vector((x,y,.05)),Vector((0,0,-1)))
    if h[0]:bras_noir(h[0],(x*1.1+R.normal()*.25,R.uniform(-.20,.40),1),R.uniform(.24,.80),R.uniform(.008,.017))
# des doigts noirs, agrippés de l'intérieur au bord de la robe
for k,(ed,s) in enumerate(((S_[2],1),(S_[-3],-1))):
    for j in range(20,NV-6,7):
        p=ed[j]+A([0,R.uniform(-.01,.01),0]);
        for q in range(4):
            o=p+A([0,(q-1.5)*.011,0]);v,f=sweep([o+A([-s*.030,0,-.012]),o+A([-s*.008,.002,.014]),o+A([s*.014,-.002,.016]),o+A([s*.030,-.008,.008])],[.0040,.0044,.0036,.001],None,5);b.add(v,f,'noir','wrist.L' if s>0 else 'wrist.R',1,70)
# ---------------- auréole de lames, derrière la tête
c=hc+A([0,.035,-.15]);n=nz(A([0,-.10,1]));y_=nz(A([0,1,.10]));x_=np.cross(y_,n)
for rr,t in((.150,.010),(.118,.005)):
    P=[c+(x_*math.sin(a)+y_*math.cos(a))*rr for a in np.linspace(0,2*math.pi,61)];v,f=sweep(P,t,t*.7,7,up=n);b.add(v,f,'or','aur')
for i in range(26):
    a=i/26*2*math.pi
    if math.cos(a)<-.72:continue
    d=x_*math.sin(a)+y_*math.cos(a);L=(.27 if i%2==0 else .16)*(1+.25*math.cos(a));v,f=slab([(-.011,0),(.011,0),(.015,L*.55),(0,L),(-.015,L*.55)],.006,[bev(.0015,1)]);b.add(place(v,c+d*.148,y=d,z=n),f,'or','aur')
# seconde auréole : de vraies lames, qu'elle détache une à une
for i in range(12):
    a=(i+.5)/12*2*math.pi;d=x_*math.sin(a)+y_*math.cos(a);o=c+n*-.10+d*.56;t_=nz(np.cross(n,d))
    v,f=slab([(-.020,.0),(.020,.0),(.026,.10),(.020,.44),(0,.56),(-.020,.44),(-.026,.10)],.010,[bev(.003,1)]);b.add(place(v,o,y=d,z=n),f,'or','lame%d'%i)
    v,f=box(.13,.018,.022,.004);b.add(place(v,o,y=d,z=n),f,'or','lame%d'%i);v,f=lathe([(.010,-.12),(.012,0)],7);b.add(place(v,o,y=d),f,'noir','lame%d'%i);v,f=ball(.017,7,5);b.add(v+o-d*.13,f,'or','lame%d'%i)
LM=[c+n*-.10+(x_*math.sin((i+.5)/12*2*math.pi)+y_*math.cos((i+.5)/12*2*math.pi))*.70 for i in range(12)]
# deux traînées noires sous le voile, là où sont les yeux
vb=BVHTree.FromPolygons([tuple(q) for q in Vv],[tuple(q) for q in Fv]);RH_=b.RH
for s in(1,-1):
    P=[];N=[]
    for t in np.linspace(0,1,16):
        o=hc+RH_@A([s*(.034+.012*t),-.004-.20*t,.0]);h=vb.ray_cast(Vector(o+A([0,0,.6])),Vector((0,0,-1)))
        if h[0]:P.append(A(h[0])+A([0,0,.0015]));N.append(A(h[1]))
    r=np.interp(np.linspace(0,1,len(P)),[0,.12,.3,1],[.004,.013,.007,.0015]);v,f=sweep(P,r,r*.25,6,up=(0,0,1));b.add(v,f,'noir','head',1,60)
M_=dict(voile=dict(c='#b9c0cc',r=.95,k='tissu',ds=True),robe=dict(c='#98a1b2',r=.95,k='tissu',ds=True),peau=dict(c='#a9afbb',r=.9,k='tissu'),noir=dict(c='#08070b',r=1,ao=0,ds=True),blanc=dict(c='#ffffff',r=1,ao=0));M_['or']=dict(c='#d79a2e',r=.4,k='metal',m=.6)
b.add(*bl(*ball(.05,6,5)),'noir','root')
b.export('/home/claude/perso/out/voilee.glb',M_,[('traine','root',A([0,yb,-.10])),('nuee0','root',A([0,.45,-.05])),('nuee1','root',A([.1,.30,-.05])),('nuee2','root',A([-.1,.30,-.05])),('aur','head',c)]+[('lame%d'%i,'root',LM[i]) for i in range(12)],dict(aur=[n.tolist(),y_.tolist()],yb=yb))
