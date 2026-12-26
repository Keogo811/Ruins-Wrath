# La Porcelaine : un duelliste de faïence brisé puis recollé. Tessons blancs et cobalt, joints d'or, deux lames taillées dans des éclats.
from kit import *
from corps import *
from eclats import *
R=np.random.default_rng(12);b=homme(.25,.75,1.,1.10);J=b.J;hc=b.hc;l=b.lk;yb=J['root'][1]+.06;yn=J['neck01'][1];X=A([1.,0,0]);Zv=(0,0,1)
# le corps du dessous : le joint. Mat d'abord, il s'embrase quand elle se recolle
V,F=b.region((l['head']<.4)&(l['foot']<.5)&(l['finger']<.1)&(l['wrist']<.5),-.004,[]);V,F=bl(V,F,[dec(.30)]);b.add(V,F,'fond','auto',1,60)
def dorure(f,w,h,garde,poids_,e,n=40,m=14,cap=(.0,1.)):
    """La nappe d'or qu'on voit entre les tessons ; absente là où il en manque."""
    G=[f(w*i/n,h*(cap[0]+(cap[1]-cap[0])*j/m),e) for i in range(n) for j in range(m+1)];F=[(i*(m+1)+j,((i+1)%n)*(m+1)+j,((i+1)%n)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m) if garde((w*(i+.5)/n,h*(cap[0]+(cap[1]-cap[0])*(j+.5)/m)))];u=sorted({i for q in F for i in q});k={a:i for i,a in enumerate(u)};b.add(A(G)[u],[tuple(k[i] for i in q) for q in F],'joint',poids_,1,60)
# torse
f,w,h,o=tube(b,[0,yb-.02,.012],[0,yn-.055,-.005],Zv,.007);bande=lambda c:.40*h<c[1]<.52*h
gt=lambda c:not(abs((c[0]/w+.04+.5)%1-.5)<.060 and .55<c[1]/h<.74)
casser(b,f,w,h,46,R,o,bleu=lambda c:c[1]<.16*h or abs(c[1]-.86*h)<.06*h,garde=gt);dorure(f,w,h,gt,'auto',-.0045,64,26)
# un trou dans la poitrine : le coeur d'or
v,F=ball(.034,12,8);p=f(w*.96,h*.645);b.add(v+p-A([0,0,.030]),F,'or','spine01',1,60)
for s,e in((1,'L'),(-1,'R')):
    a,c,d=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e];h_,k,q=J['upperleg01.'+e],J['lowerleg01.'+e],J['foot.'+e]
    for p0,p1,t0,t1,n,bo,bl_ in((a,c,.22,.88,9,'upperarm01.'+e,(.84,.0)),(c,d,.12,1.0,11,'lowerarm01.'+e,(.80,.14)),(h_,k,.55,.90,9,'upperleg01.'+e,(.70,.0)),(k,q,.12,.97,14,'lowerleg01.'+e,(.86,.16))):
        f,w,h,o=tube(b,p0,p1,Zv if p0 is not a and p0 is not c else (0,0,1),.006,t0=t0,t1=t1);casser(b,f,w,h,n,R,o,bone=bo,bleu=lambda z,h=h,B=bl_:z[1]<B[1]*h or z[1]>B[0]*h);dorure(f,w,h,lambda c:1,bo,-.0045,40,18)
    # épaules : deux calottes de vase, l'une ébréchée
    ax=nz(a-J['clavicle.'+e]);z=nz(ax*.75+A([0,.65,0]));y=A([0,0,1.]);x=np.cross(y,z);r=.098 if e=='R' else .090
    def cal(u,v,o_=a+A([0,.004,0]),x=x,y=y,z=z,r=r,e=e):
        t=u/r;g=v/r*1.0;rr=r*(1+.10*max(0,g-1.05));return o_+(x*math.cos(t)*1.0+y*math.sin(t)*.95)*rr*math.sin(g)+z*rr*math.cos(g)
    casser(b,cal,2*math.pi*r,r*1.52,15,R,lambda P,a=a:P-a,bone='upperarm01.'+e if 0 else 'clavicle.'+e,bleu=lambda c:c[1]>r*1.18,garde=lambda c,e=e:not(e=='R' and c[1]>r*1.0 and .2<(c[0]/(2*math.pi*r))<.55))
    v,F=lathe([(r*.96*math.sin(g),r*.94*math.cos(g)) for g in np.linspace(1.42,.02,8)],22);b.add(place(v,a+A([0,.004,0]),y=z,z=y),F,'joint','clavicle.'+e,1,60)
    # pied : sabot pointu
    P=[q+A([0,.075,-.012]),q+A([0,.0,-.010]),q+A([s*.004,-.045,.045]),A([q[0]+s*.008,.022,q[2]+.115]),A([q[0]+s*.010,.012,q[2]+.205])];V,F=sweep(crv(P,16),np.interp(np.linspace(0,1,16),[0,.25,.6,.85,1],[.040,.046,.047,.034,.005]),np.interp(np.linspace(0,1,16),[0,.25,.6,.85,1],[.044,.050,.042,.020,.004]),12,up=(0,.3,1));b.add(V,F,'porc','foot.'+e,1,50)
    V,F=sweep(crv([q+A([s*.01,-.004,-.03]),A([q[0]+s*.004,.03,q[2]-.055]),A([q[0]+s*.004,.0,q[2]-.062])],8),np.linspace(.020,.004,8),n=8,up=(0,0,1));b.add(V,F,'joint','foot.'+e,1,50)
    # lame : un long éclat, tranchant biseauté, posé dans le prolongement de l'avant-bras
    H=b.hand[e];dd,up,nn=H['d'],H['up'],H['n'];L=1.06 if e=='R' else .74;o_=d-dd*.02
    G=[(0,-.018),(.10,-.034),(.24,-.050),(.40,-.046),(.62,-.043),(.80,-.030),(1.0,.004),(.90,.022),(.70,.026),(.46,.034),(.30,.028),(.16,.036),(.05,.020)];n=len(G);V=[];Q=lambda t,x,z:o_+dd*(t*L)+up*(-x*(1.25 if e=='R' else 1.1))+nn*z
    for t,x in G:V.append(Q(t,x,0))
    for t,x in G:m=.5*(t-.5)+.5;V.append(Q(.06+.80*t,x*.45,.008));
    for t,x in G:V.append(Q(.06+.80*t,x*.45,-.008))
    F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[((i+1)%n,i,2*n+i,2*n+(i+1)%n) for i in range(n)]+[tuple(range(n,2*n)),tuple(range(3*n-1,2*n-1,-1))];V=A(V);F=orient(V,F,lambda P:P-V.mean(0));b.add(V,F,'lame','wrist.'+e,1,12)
    for pts in(((.05,.0),(.20,-.012),(.31,.006),(.44,-.014),(.60,.002),(.76,-.010),(.93,.004)),((.31,.006),(.36,.030)),((.44,-.014),(.49,-.043)),((.60,.002),(.66,.025)),((.20,-.012),(.17,-.040))):
        for z in(1,-1):V,F=sweep([Q(t,x,z*(.0085 if abs(x)<.02 else .004)) for t,x in pts],.0034,.0026,5,up=nn);b.add(V,F,'or','wrist.'+e,1,70)
    # liens d'or qui tiennent la lame au poignet
    for k_ in(-.03,.0,.028):
        P=[d+dd*(.0+k_)+up*math.cos(g)*.040+nn*math.sin(g)*.034 for g in np.linspace(0,2*math.pi,15)];V,F=sweep(P,.0045,.0045,5);b.add(V,F,'or','wrist.'+e,1,70)
# jupe : la panse d'un vase renversé, brisée par le bas et ouverte devant
def vase(u,v,r0=.158):
    a=u/r0;q=v/.70;rr=r0*1.02+.150*math.sin(min(1,q*1.5)*math.pi/2)**1.1-.050*max(0,q-.55)/.45+.10*max(0,q-.72)**1.5/.15;return A([math.sin(a)*rr*1.06,yb+.015-v*.97,math.cos(a)*rr*.95+.012])
W=2*math.pi*.158;dv=lambda P:(P-A([0,0,.012]))*A([1,0,1]);wj=jupe(b,yb,.80,.62,.05)
def garde(c):
    t=((c[0]/W+.5)%1-.5)*360;q=c[1]/.70;lim=.98-.22*math.sin(c[0]*23)-.18*math.sin(c[0]*51+1);return q<lim and not(abs(t-14)<5+15*q) and not(130<t<160 and q>.5)
for c,poly in cellules(semis(W,.70,74,R),W,.70,.0034,R):
    if not garde(c):continue
    V,F=tesson(poly,c,vase,.007);F=orient(V,F,dv);V,F=bl(V,F,[sol(.007,-1)]);m=V.mean(0);T=np.zeros((1,len(b.names)));wj(m[None],T,b.idx)
    def wt(P,Wg,ix,T=T):
        for i in np.nonzero(T[0])[0]:Wg[:,i]=T[0,i]
    b.add(V,F,'bleu' if .20<c[1]/.70<.34 or c[1]/.70>.80 else 'porc',wt,float(R.uniform(.94,1)),26)
n=64;G=[];FF=[]
for i in range(n+1):
    for j in range(13):u=W*i/n;v=.68*j/12;p=vase(u,v);G.append(p-nz(dv(p[None])[0])*.017)
for i in range(n):
    for j in range(12):
        if garde((W*(i+.5)/n,.68*(j+.5)/12)):FF.append((i*13+j,i*13+j+1,(i+1)*13+j+1,(i+1)*13+j))
used=sorted({i for f in FF for i in f});mp={k:i for i,k in enumerate(used)};b.add(A(G)[used],[tuple(mp[i] for i in f) for f in FF],'joint',wj,1,60);b.add(A(G)[used]-A([nz(dv(g[None])[0])*.004 for g in A(G)[used]]),[tuple(mp[i] for i in f)[::-1] for f in FF],'fond',wj,1,60)
anneau(b,yb+.010,.016,.040,.010,'bleu','root');anneau(b,yb+.036,.018,.008,.010,'or','root')
# le col : l'encolure évasée d'un vase, cassée d'un côté, plus haute que la nuque
def col(u,v,r0=.082):
    a=u/r0;q=v/.34;r=r0+.022-.020*math.sin(min(1,q*2)*math.pi)+.150*q**1.9;return A([math.sin(a)*r*1.12,yn-.055+v*.92,math.cos(a)*r-.028])
Wc=2*math.pi*.082
def gc(c):
    t=((c[0]/Wc+.5)%1-.5)*360;q=c[1]/.34;return q<.16+.84*float(ss(60,125,abs(t)))-.10*math.sin(t*.13) and not(-128<t<-92 and q>.40)
casser(b,col,Wc,.34,38,R,lambda P:(P-A([0,0,-.022]))*A([1,0,1]),garde=gc,bone='spine01',bleu=lambda c:c[1]>.26 or c[1]<.04,ep=.007)
def anneau_(z):
    P=[J['neck01']+A([0,z-.004,.004*z/.05])+A([math.sin(a)*.056,0,math.cos(a)*.060]) for a in np.linspace(0,2*math.pi,21)];V,F=sweep(P,.0042,.0042,5);b.add(V,F,'or','neck01',1,70)
# tête : un oeuf d'émail sans visage. Un morceau manque ; dedans, le noir et une braise
def oeuf(u,v,r=.094):
    a=u/r;g=v/r;return hc+A([0,.006,.004])+A([math.sin(a)*math.sin(g)*(.088-.026*max(0,g-1.7)),math.cos(g)*.146-.010*math.sin(g),math.cos(a)*math.sin(g)*(.104 if math.cos(a)>0 else .110)])
def tete(c):
    a=(c[0]/.094+math.pi)%(2*math.pi)-math.pi;g=c[1]/.094;return not(-1.35<a<-.12 and .75<g<1.45)
casser(b,oeuf,2*math.pi*.094,.094*2.86,17,R,lambda P:P-hc,garde=tete,bone='head',joint=.0026,ep=.006,rel=2,bleu=lambda c:0)
v,F=ball(.078,16,12,(1.,1.66,1.18));b.add(v+hc+A([0,.004,.0]),F,'vide','head',1,60);v,F=ball(.013,10,7);b.add(v+hc+A([-.034,.020,.088]),F,'or','head',1,60)
V,F=b.region((l['neck01']>.4),.003,[]);b.add(V,F,'fond','auto',1,60);[anneau_(z) for z in(.012,.034,.056)]
# larme de cobalt sur le masque intact, comme un trait de pinceau
for a0,g0,g1,dr in((.42,1.28,2.02,.10),(.20,1.36,1.70,-.02)):
    P=[oeuf((a0+dr*math.sin(t*3))*.094,(g0+(g1-g0)*t)*.094) for t in np.linspace(0,1,12)];P=[p+nz(p-hc)*.0065 for p in P];V,F=sweep(P,np.sin(np.linspace(.4,math.pi,12))*.0062+.001,.0014,6,up=nz(A(P)-hc));b.add(V,F,'trait','head',1,70)
# éclats en suspens derrière les épaules : ce qui n'a jamais retrouvé sa place
for i in range(9):
    a=(i-4)*.34;p=A([math.sin(a)*(.42+.07*(i%2)),yn+.16+.16*math.cos(a)+.05*((i*7)%3),-.20-.05*math.cos(a)]);s_=.036+.030*((i*5)%3)/2;v,F=slab([(-s_*.5,-s_*.9),(s_*.55,-s_*.5),(s_*.35,s_*.8),(-s_*.15,s_*1.5),(-s_*.6,s_*.3)],.007,[bev(.0015,1)]);b.add(place(v,p,y=nz(A([math.sin(a),1.1,-.2])),z=nz(A([math.sin(a)*.6,.2,-1]))),F,'bleu' if i%3==1 else 'porc','spine01',1,26)
M_=dict(porc=dict(c='#eef0ee',r=.2,k='laque',aok=.55),bleu=dict(c='#1f3f9c',r=.2,k='laque',aok=.5),trait=dict(c='#1f3f9c',r=.3),lame=dict(c='#f4f6f4',r=.1,k='metal',m=.4,aok=.3),joint=dict(c='#c98f25',r=.8,ds=True,aok=.3),fond=dict(c='#16151d',r=.3,k='laque',ds=True),vide=dict(c='#0a0a10',r=1.),**{'or':dict(c='#ffb52e',r=.3,ao=0,m=.5,k='metal')})
if __name__=='__main__':b.export('out/porcelaine.glb',M_)
