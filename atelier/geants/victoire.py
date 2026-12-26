# La Victoire : sans tête, sans bras, des ailes de lames. Elle ne descend jamais de sa proue.
import sys;sys.path.insert(0,'/home/claude/perso')
from pose import *
b=femme();b.parts=[];R=np.random.RandomState(12)
poser(b,{'root':[((1,0,0),7)],'spine03':[((0,1,0),9),((1,0,0),-7)],'spine01':[((0,1,0),7),((1,0,0),-8)],'upperleg01.R':[((1,0,0),-30)],'lowerleg01.R':[((1,0,0),20)],'foot.R':[((1,0,0),4)],'upperleg01.L':[((1,0,0),16)],'lowerleg01.L':[((1,0,0),12)],'foot.L':[((1,0,0),-20)],'upperarm01.L':[((0,0,1),30)],'upperarm01.R':[((0,0,1),-30)]})
dy=-b.V[:,1].min();BY=.66
arm=sum(b.lk[k] for k in('lowerarm01','wrist','finger'));yn=b.J['neck01'][1]+.012;tete=(b.V[:,1]>yn+.030*noise(b.V,9))&((b.lk['head']+b.lk['neck01'])>.25)
def moign(e):
    a,c=b.J['upperarm01.'+e],b.J['lowerarm01.'+e];d=nz(c-a);return a,d,(b.V-a)@d/np.linalg.norm(c-a)
cut=tete|(arm>.2)
for e in'LR':a,d,t=moign(e);cut|=(b.lk['upperarm01']>.4)&(t>.42+.10*noise(b.V+3,10))&(np.sign(b.V[:,0])==np.sign(a[0]))
Up=lambda v:np.asarray(v)+A([0,dy+BY,0])
def ad(vf,m,c=1.,cr=45,o='statue'):
    if len(vf[1])>0 and len(vf[0])>0:b.add(Up(vf[0]),vf[1],m,o,c,cr)
    else:print('vide',m)
ad(b.region(~cut,.0015,[sub(1)]),'chair')
# cassures : roche claire
def casse(o,d,r,h=.03):
    v,f=sdf(lambda P:smax(S.ell(P,A(o)-nz(d)*.02,(r,r,r)),((P-A(o))@nz(d))-h-.022*noise(P,16)-.010*noise(P,40),.004)+.002*noise(P,60),A(o)-r*1.5,A(o)+r*1.5,.0065);ad((v,f),'casse',1,25)
casse(b.J['neck01']+A([0,-.004,.006]),(0,1,.12),.050,.012)
for e in'LR':a,d,t=moign(e);casse(a+d*np.linalg.norm(b.J['lowerarm01.'+e]-a)*.40,d,.041,.006)
# ---------------- robe mouillée par le vent
tr=[q for q in b.F if all((arm[j]<.3 and b.lk['upperarm01'][j]<.5) for j in q)];TB=BVHTree.FromPolygons([tuple(v) for v in b.V],tr)
def ray(o,d,m=.7):
    h=TB.ray_cast(Vector(o+d*m),Vector(-d));return m-h[3] if h[0] else 0.
yb=b.J['root'][1]+.10;m_=(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01','clavicle.L','clavicle.R'))>.55)&(b.V[:,1]<yn-.10+.04*np.sin(b.V[:,0]*20))&(b.V[:,1]>yb-.12)
ad(b.region(m_,.007,[sub(1),sol(.004)],lambda V:.0050*(1-np.abs(np.sin(V[:,0]*70+V[:,1]*22+5*noise(V,4))))**2+.002*noise(V,22)),'robe',1,60)
NA,NV=230,54;G=np.zeros((NA,NV,3));bas_=b.V[:,1].min()+.03;cx=lambda y:A([0,y,np.interp(y,[bas_,yb-.5,yb],[.02,.03,.0])]);RB=np.zeros((NA,NV));an=np.linspace(0,2*math.pi,NA,endpoint=False)
for i,a in enumerate(an):
    d=A([math.sin(a),0,math.cos(a)])
    for j in range(NV):y=yb+(bas_-yb)*(j/(NV-1));RB[i,j]=ray(cx(y),d)
from scipy.ndimage import maximum_filter
RB=maximum_filter(RB,size=(9,3),mode=('wrap','nearest'));RB=gaussian_filter(RB,(2.2,1.2),mode=('wrap','nearest'));RH=RB.copy()
for j in range(1,NV):
    st=(yb-bas_)/(NV-1);cl=.25+2.2*ss(-.1,.7,np.cos(an));RH[:,j]=np.maximum(RB[:,j],RH[:,j-1]-cl*st)
RH=gaussian_filter(RH,(2,1),mode=('wrap','nearest'))
for i,a in enumerate(an):
    d=A([math.sin(a),0,math.cos(a)]);bk=ss(-.35,1,-math.cos(a));sd=abs(math.sin(a))
    for j in range(NV):
        q=j/(NV-1);y=yb+(bas_-yb)*q;w=a+q*.9*math.sin(a)+.05*math.sin(q*9+a*3)
        fo=(1-abs(math.sin(w*10+1.1*math.sin(a*2))))**1.7*1.4+.6*(1-abs(math.sin(w*17+2)))**1.7-.75
        am=.006+.018*q+.055*q*bk+.020*q*sd;v_=q**1.35
        p=cx(y)+d*(RH[i,j]+.008+am*fo);p=p+A([.16*math.sin(a)*v_*bk+.05*math.sin(a*5+q*7)*v_*bk,.10*v_*bk*(1+math.sin(a*4+q*3)*.6)+.02*math.sin(a*11)*q*q,-(.62*bk+.10*sd)*v_-.05*bk*math.sin(q*10+a*6)*q]);G[i,j]=p
ad(bl(G.reshape(-1,3),[(i*NV+j,i*NV+j+1,((i+1)%NA)*NV+j+1,((i+1)%NA)*NV+j) for i in range(NA) for j in range(NV-1)],[sol(.008,-1)]),'robe',1,75)
# pan d'étoffe qui claque derrière, de l'épaule à la hanche
for (p0,p1,L,w,ph) in((A([.10,yb+.05,-.10]),A([-.12,yb+.02,-.08]),1.05,.22,0),(A([-.12,yn-.16,-.09]),A([.02,yn-.14,-.12]),.95,.16,2)):
    nu,nv=22,60;V=[]
    for i in range(nu+1):
        u=i/nu
        for j in range(nv+1):
            q=j/nv;p=p0+(p1-p0)*u;s_=(u-.5)*w*q*1.5;fo=.040*q**.6*math.sin(u*19+q*3+ph)
            V.append(p+A([s_+.10*math.sin(q*7+ph)*q,-.10*q+.13*q*math.sin(q*6.5+ph+u*.9)+fo*.8+.16*q*q,-L*q+fo*.4]))
    ad(bl(A(V),[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)],[sol(.007)]),'robe',1,75)
q=[];
for a in np.linspace(0,2*math.pi,61)[:-1]:d=A([math.sin(a),0,math.cos(a)]);q.append(A([0,yb+.01,.0])+d*(ray(A([0,yb+.01,.0]),d)+.018))
q=np.r_[q,q[:1]];ad(sweep(gaussian_filter1d(A(q),1.5,axis=0,mode='wrap') if 0 else q,.016,.010,8,up=nz(A(q)-A([0,yb+.01,0]))),'or')
# ---------------- les ailes
def plume(L,w,rompu=0.,cour=.10):
    """Plume le long de +Y, dessus vers +Z."""
    n=14;V=[];F=[];K=[-1,-.5,0,.5,1]
    for i in range(n+1):
        t=i/n;ww=w*(.55+.45*ss(0,.25,t))*(1-ss(.72,1.0,t)**1.6*.96);y=L*t
        for k in K:V.append((k*ww/2,y-(.10*w*abs(k) if t>.9 else 0),(.010*(1-abs(k))+cour*L*(-t*t)*.35)*1.0+.003*math.sin(t*60)*(abs(k)>.4)))
    for i in range(n):
        for k in range(4):F.append((i*5+k,i*5+k+1,(i+1)*5+k+1,(i+1)*5+k))
    V=A(V)
    if rompu:
        ok=[f for f in F if V[list(f)][:,1].mean()<L*rompu+.02*math.sin(V[f[0]][0]*300)];F=ok;u=sorted({i for f in F for i in f});r={o:i for i,o in enumerate(u)};V=V[u];F=[tuple(r[i] for i in f) for f in F]
    return bl(V,F,[sol(.012,1)])
for s in(1,-1):
    o=b.J['spine01']+A([s*.055,.030,-.075]);C=crv([o,o+A([s*.16,.26,-.16]),o+A([s*.42,.62,-.22]),o+A([s*.82,.86,-.20]),o+A([s*1.18,.84,-.14])],80);r=np.interp(np.linspace(0,1,80),[0,.2,.55,.9,1],[.055,.072,.058,.034,.012])
    PV=[Up(C[0]),Up(C[30]),Up(C[56])];n1='LR'[s<0]
    def wa(P,W,ix,t=None):
        d,q=cKDTree(Up(C)).query(P);t=q/79.;W[:,ix['a%s1'%n1]]=1-ss(.30,.46,t);W[:,ix['a%s3'%n1]]=ss(.62,.78,t);W[:,ix['a%s2'%n1]]=np.clip(1-W[:,ix['a%s1'%n1]]-W[:,ix['a%s3'%n1]],0,1)
    globals()['PV_'+n1]=PV;ad(sweep(C,r,r*.8,12,up=(0,0,1)),'aile',1,50,wa)
    pt=lambda t:A([np.interp(t,np.linspace(0,1,80),C[:,k]) for k in range(3)])
    def rang(n,t0,t1,L0,L1,w,dz,m,md=None,seed=0):
        for i in range(n):
            u=i/(n-1);t=t0+(t1-t0)*u;p=pt(t);k=ss(.15,1,t);d=nz(A([s*(.06+.95*k**1.4),-1.0+.92*k**1.7,-.30+.16*k]));L=(L0+(L1-L0)*math.sin(min(1,u*1.12)*math.pi/2))*(1+.05*R.normal());rp=R.uniform(.45,.75) if R.rand()<.07 else 0
            n_=nz(A([s*-.10,.12,1])-d*(A([s*-.10,.12,1])@d));tw=R.normal()*.06;z=nz(n_+np.cross(d,n_)*tw);v,f=plume(L,w,rp);v=place(v,p+n_*(dz+.004*(i%2))-d*.02,y=d,z=z);os_=(lambda P,W,ix,t=t:[W.__setitem__((slice(None),ix['a%s%d'%(n1,k+1)]),x) for k,x in enumerate(((1-ss(.30,.46,t)),(1-(1-ss(.30,.46,t))-ss(.62,.78,t)),ss(.62,.78,t)))]);ad((v,f),m,1-.08*(i%2),50,os_)
            if md and not rp:
                w2,g=plume(L*.30,w*.98);w2=A(w2);v2,f2=plume(L*1.012,w*1.06);ok=[q for q in f2 if v2[list(q)][:,1].mean()>L*.70];uu=sorted({a for q in ok for a in q});rr={a:c for c,a in enumerate(uu)};v2=v2[uu]*A([1,1,1.35]);ad((place(v2,p+n_*(dz+.004*(i%2))-d*.02,y=d,z=z),[tuple(rr[a] for a in q) for q in ok]),md,1,50,os_)
    rang(26,.10,1.0,.62,1.16,.125,-.012,'plume','or');rang(24,.10,.98,.42,.72,.105,.010,'aile');rang(24,.08,.97,.26,.42,.085,.028,'plume');rang(24,.06,.95,.13,.22,.066,.046,'aile')
# ---------------- couronne de laurier, posée sur l'absence
c=b.J['neck01']+A([0,.24,.03])
for i in range(40):
    a=i/40*2*math.pi
    if abs(a-math.pi)<.16 and 0:continue
    p=c+A([math.sin(a)*.105,.015*math.cos(a),math.cos(a)*.122]);tg=A([math.cos(a),0,-math.sin(a)])*(1 if a<math.pi else -1)*-1
    for k in(-1,0,1):
        v,f=slab([(0,-.004),(.013,.022),(.009,.045),(0,.060),(-.009,.045),(-.013,.022)],.004,[]);ad((place(v,p,y=nz(tg+A([0,.55*k,0])+A([math.sin(a),0,math.cos(a)])*.35*(k==0)),z=nz(A([math.sin(a),.2,math.cos(a)]))),f),'or',1,30)
# ---------------- la proue
lar=lambda z,y:(.43*np.clip(1-np.clip((z+.05)/1.22,0,1)**2.0,0,1)+.0)*(.62+.38*ss(0,.55,y))
def coque(P):
    x,y,z=np.abs(P[...,0]),P[...,1],P[...,2];zz=z-.22*ss(0,.7,y)*ss(.2,1.2,z);w=lar(zz,y);q=(x-w)*.75;haut=.60+.13*ss(.5,1.25,z)+.05*ss(-.2,-1,z);q=smax(q,y-haut,.012);q=smax(q,-y+.02,.03);q=smax(q,-(z+.98+.05*noise(P,7)),.01)
    for yy in(.14,.27,.40,.52):q=q+.012*np.exp(-((y-yy-.13*ss(.3,1.25,z)*(yy/.6))/.008)**2)
    ch=np.minimum(np.abs(((z+.04)/.27)%1-.5)*.27,1);return q
v,f=sdf(coque,(-.50,0,-1.10),(.50,.80,1.42),.018,.5);b.add(v,f,'coque','root',1,35)
hb=BVHTree.FromPolygons([tuple(q) for q in v],[tuple(q) for q in f])
def cote(s,y,z):
    h=hb.ray_cast(Vector((s*2,y,z)),Vector((-s,0,0)));return (A(h[0]),A(h[1])) if h[0] else (A([s*.4,y,z]),A([s,0,0]))
for s in(1,-1):
    for y,r,m in((.545,.024,'or'),(.335,.016,'aile')):
        P=[];N_=[]
        for z in np.linspace(-.92,1.16,30):p,n=cote(s,y+.12*ss(.3,1.25,z)*(y/.6),z);P.append(p+n*.006);N_.append(n)
        w,g=sweep(gaussian_filter(A(P),(1,0)),r,r*.8,8,up=A(N_));b.add(w,g,m,'root')
    # l'oeil peint des navires
    p,n=cote(s,.47,.84);
    for (rx,ry,h,m) in((.120,.062,.010,'ivoire'),(.046,.046,.020,'feu'),(.020,.020,.030,'noir')):
        o_=[(rx*math.cos(a)*1,ry*math.sin(a)) for a in np.linspace(0,2*math.pi,31)[:-1]];w,g=slab(o_,h*2,[]);b.add(place(w,p,z=n,y=(0,1,0)),g,m,'root')
    # rames brisées
    for i,z in enumerate(np.linspace(-.80,.34,6)):
        p,n=cote(s,.44,z);w,g=torus(.030,.010,16,6);b.add(place(w,p+n*.006,y=n),g,'or','root')
        L=R.uniform(.25,.95);d=nz(n+A([0,-.55+R.normal()*.12,-.25+R.normal()*.1]));w,g=lathe([(.017,-.05),(.017,L*.6),(.015,L),(.004,L+.05)],8);b.add(place(w,p,y=d),g,'bois','rames%s%d'%('L' if s>0 else 'R',i))
        globals().setdefault('RA',{})['rames%s%d'%('L' if s>0 else 'R',i)]=p
# éperon de bronze à trois lames
for y,L in((.12,.30),(.20,.40),(.28,.30)):w,g=slab([(-.05,0),(.05,0),(.036,L*.7),(0,L),(-.036,L*.7)],.026,[bev(.004,1)]);b.add(place(w,(0,y,1.06),y=(0,.05,1),z=(0,1,0)),g,'or','root')
w,g=box(.13,.26,.22,.02);b.add(w+A([0,.20,1.04]),g,'or','root')
w,g=sweep(crv([(0,.66,1.30),(0,.86,1.46),(0,1.06,1.42),(0,1.12,1.26),(0,1.02,1.18)],24),np.linspace(.060,.022,24),np.linspace(.05,.02,24),10);b.add(w,g,'coque','root')
# goémon et chaînes d'ancre
for s in(1,-1):
    p,n=cote(s,.30,.62);d=A([s*.2,-1.0,.1])
    for i in range(15):
        w,g=torus(.030,.0085,14,6);w=w*A([1,1,1.5]);z=nz(d);y=nz(np.cross(z,A([1,0,0]) if i%2 else A([0,.1,1])));b.add(place(w,p+n*.03,y=y,z=z),g,'fer','root');p=p+z*.066
    if s>0:
        w,g=sweep([p,p+A([0,-.30,0])],.020,None,8);b.add(w,g,'fer','root');w,g=sweep(crv([p+A([-.19,-.14,0]),p+A([-.12,-.29,0]),p+A([0,-.33,0]),p+A([.12,-.29,0]),p+A([.19,-.14,0])],16),np.r_[np.linspace(.006,.022,8),np.linspace(.022,.006,8)],None,8);b.add(w,g,'fer','root')
M_=dict(chair=dict(c='#c4b79c',r=.9,k='tissu'),robe=dict(c='#b3a689',r=.9,k='tissu',ds=True),casse=dict(c='#cfc3a9',r=1,k='tissu'),plume=dict(c='#c9bea5',r=.9,k='tissu',ds=True),aile=dict(c='#a99c80',r=.9,k='tissu',ds=True),coque=dict(c='#6b7480',r=.95,k='tissu'),bois=dict(c='#7a5533',r=.9,k='tissu'),fer=dict(c='#2e3033',r=.6,k='metal'),ivoire=dict(c='#f2ead6',r=.8),noir=dict(c='#0a090c',r=1),feu=dict(c='#ff7a1e',ao=0));M_['or']=dict(c='#d9a02e',r=.4,k='metal',m=.6)
def bon(p):
    V=p[0];T=[(f[0],f[k],f[k+1]) for f in p[1] for k in range(1,len(f)-1)]
    if not T:return False
    T=A(T);return (np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1)>1e-13).any()
print([(i,p[2],len(p[0]),len(p[1])) for i,p in enumerate(b.parts) if not bon(p)][:6]);b.parts=[p for p in b.parts if bon(p)]
b.export('/home/claude/perso/out/victoire.glb',M_,[('statue','root',Up(A([0,b.V[:,1].min(),0])))]+[(f'a{e}{k+1}','statue' if k==0 else f'a{e}{k}',globals()['PV_'+e][k]) for e in'LR' for k in range(3)]+[(k,'root',p) for k,p in RA.items()])
