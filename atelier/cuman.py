from kit import *
from corps import *
b=homme(.9,.3,ech=1.118,jambes=1.10,mains=1.13);J=b.J;hc=b.hc;K=1.17
MO=A([0,0,0.])
H=lambda P:np.asarray(P)*K+hc+A([0,.004,-.012])
def head(VF,mat,c=1.,cr=38):b.add(H(np.asarray(VF[0])+MO),VF[1],mat,'head',c,cr)
both=((1,'L'),(-1,'R'));l=b.lk;R1=np.random.RandomState(11);fw=(0,0,1);yn=J['neck01'][1];yb=J['root'][1]+.055;yS=J['spine01'][1]
# ---- caftan : manches larges ; braies bouffantes ; bandes d'avant-bras
def am(V): # abscisse le long de l'avant-bras 0..1
    t=np.zeros(len(V))
    for e in'LR':
        a,w=J['lowerarm01.'+e],J['wrist.'+e];q=((V-a)@(w-a))/((w-a)@(w-a));t=np.where(V[:,0]*(1 if e=='L' else -1)>.12,q,t)
    return t
tb=am(b.V);top=(l['head']<.5)&(l['finger']<.3)&(b.V[:,1]>J['upperleg01.L'][1]-.02)&~((l['lowerarm01']+l['wrist']>.4)&(tb>.42))
V,F=b.region(top,lambda V:.019+.020*np.clip(am(V)+.35,0,.9)*(np.abs(V[:,0])>.2),[sub(1)],plis(b,1.9));V,F=bl(V,F,[sol(.004),dec(.40)]);b.add(V,F,'caftan')
V,F=b.region((l['lowerarm01']+l['wrist']>.4)&(tb>.15)&(tb<1.02)&(l['finger']<.3),.007,[sub(1)],lambda V:.0035*np.sin(am(V)*62+V[:,2]*18));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'bandes')
ya=J['foot.L'][1];yk=J['lowerleg01.L'][1]
V,F=b.region((b.V[:,1]<J['upperleg01.L'][1]+.05)&(b.V[:,1]>ya+.225)&(l['foot']<.5)&(l['wrist']<.1)&(l['lowerarm01']<.1),lambda V:.007+.024*ss(ya+.24,ya+.36,V[:,1])*(1-ss(yk+.0,yk+.16,V[:,1])),[sub(1)],plis(b,1.8));V,F=bl(V,F,[dec(.5)]);b.add(V,F,'braies')
V,F=b.region((l['finger']+l['wrist'])>.35,.0034,[sub(1)],lambda V:.0012*noise(V,60));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'cuir')
# ---- silhouette de l'armure : un coffre droit, indépendant du corps
T_=b.V[(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))>.75)&(b.V[:,1]>yb-.02)&(b.V[:,1]<yn-.10)];RX=np.percentile(np.abs(T_[:,0]),98)+.036;ZC=(T_[:,2].max()+T_[:,2].min())/2;RZ=(T_[:,2].max()-T_[:,2].min())/2+.042
def coffre(a,y):
    """a en degrés, 0 devant ; section en superellipse."""
    t=math.radians(a);k=.93+.07*float(ss(yb,yS,y))-.06*float(ss(yS+.06,yn,y));s_,c=math.sin(t),math.cos(t);r=(abs(s_/(RX*k))**2.7+abs(c/(RZ*k))**2.7)**(-1/2.7);return A([s_*r,y,ZC+c*r])
def nrm(f,u,v):
    p=f(u,v);n=nz(np.cross(A(f(u+1.5,v))-A(f(u-1.5,v)),A(f(u,v+.004))-A(f(u,v-.004))));return p,-n if n@(p-A([0,p[1],ZC]))<0 else n
def plaque(w,h):
    v,f=slab([(-w/2,-h/2),(w/2,-h/2),(w/2,h*.24),(w*.36,h*.41),(0,h/2),(-w*.36,h*.41),(-w/2,h*.24)],.0042,[]);return v,f
def rang(f,us,v,w,h,bone,mat='lamelle',bas='laniere',ep=.0095,fente=True):
    """Un rang de lamelles à tête ronde, lacé sur sa bande de cuir colorée."""
    for k,u in enumerate(us):
        p,n=nrm(f,u,v);up=nz(A(f(u,v+.01))-A(f(u,v-.01)));q=plaque(w,h);M=lambda P,z=0.:place(rot(np.asarray(P),(1,0,0),-4),p+n*(ep+.0012*(k%2)+z),z=n,y=up);bn=bone(p) if bone is osT else bone;b.add(M(q[0]),q[1],mat,bn,1,25)
        if fente:
            for s in(-1,1):
                x=s*w*.17;b.add(M([(x-.0014,-h*.32,.0025),(x+.0014,-h*.32,.0025),(x+.0014,h*.06,.0025),(x-.0014,h*.06,.0025)]),[(0,1,2,3)],'fente',bn,1,20)
    uu=np.linspace(us[0],us[-1],max(3,len(us)))if len(us)<400 else us
    Q=[];N_=[]
    for u in uu:p,n=nrm(f,u,v-h*.60);Q.append(p+n*.0085);N_.append(n)
    V,F=strap(Q,h*.30,.0050,A(N_));bn=bone(Q[len(Q)//2]) if bone is osT else bone;b.add(V,F,bas,bn,1,50)
osT=lambda p:'spine01' if p[1]>yS-.05 else 'spine03' if p[1]>yb+.12 else 'spine05'
# doublure de cuir
an=np.linspace(-180,180,97);ys=np.linspace(yb-.02,yn-.075,12);V=A([coffre(a,y) for a in an for y in ys]);F=[(i*12+j,(i+1)*12+j,(i+1)*12+j+1,i*12+j+1) for i in range(96) for j in range(11) if ys[j]<yS+.02 or abs(an[i]+1.9)<54 or abs(an[i]+1.9)>126];V,F=weld(V,F);V,F=bl(V,F,[sol(.004,-1)]);b.add(V,F,'cuir_r',lambda P,W,ix:(W.__setitem__((slice(None),ix['spine01']),ss(yb+.05,yS+.02,P[:,1])),W.__setitem__((slice(None),ix['spine05']),1-ss(yb+.05,yS+.02,P[:,1]))))
NR=7;hp=.060;pas=(yn-.115-(yb+.075))/(NR-1)
for i in range(NR):
    y=yb+.080+i*pas;lim=180 if y<yS-.0 else 50-6*(y-yS)/.1
    if lim==180:rang(coffre,np.arange(-180,180,7.2)+(3.6 if i%2 else 0),y,.030,hp,osT,bas='laniere' if i%2 else 'laniere2')
    else:
        rang(coffre,np.arange(-lim,lim+.1,6.6),y,.030,hp,'spine01',bas='laniere' if i%2 else 'laniere2');rang(coffre,180+np.arange(-lim,lim+.1,7.),y,.030,hp,'spine01',bas='laniere' if i%2 else 'laniere2')
# encolure et bretelles d'épaule en cuir clouté
for s,e in both:
    q=crv([coffre(s*34,yn-.085)+A([0,0,.012]),A([s*.150,yn-.018,ZC+RZ*.55]),A([s*.158,yn+.022,ZC]),A([s*.150,yn-.018,ZC-RZ*.6]),coffre(180-s*34,yn-.085)+A([0,0,-.012])],18);N_=[nz(A([0,math.sin(t),math.cos(t)])) for t in np.linspace(.25,math.pi-.25,18)];V,F=strap(q,.075,.012,A(N_),.003);b.add(V,F,'laniere2','spine01');V,F=strap(q+A(N_)*.007,.052,.006,A(N_),.002);b.add(V,F,'cuir','spine01')
    for i in range(1,17,3):v,f=lathe([(.0065,0),(.0065,.003),(.003,.0055)],8);b.add(place(v,q[i]+A(N_[i])*.0105,y=N_[i]),f,'bronze','spine01')
# ---- jupons : tunique claire plissée dessous, caftan épais dessus, fendu devant
def bas_c(a):p=coffre(a,yb);n=nz(p-A([0,p[1],ZC]));return p,n
at=bas_c;wj=jupe(b,yb,.92,.60,.06,cz=ZC)
drape(b,at,yb-.03,0,360,lambda u:.735,lambda q,a:-.030+.085*q,lambda i,q:.016*q**.7*(math.sin(i*2*math.pi*26)+.4*math.sin(i*2*math.pi*11+q*2)),'tunique',wj,150,9,t=.002)
pl=lambda ph:(lambda i,q:q**.75*(.030*math.sin(i*11+ph)+.013*math.sin(i*25+ph*2+q*2.5)+.007*math.sin(i*47+q*4)))
PA=((-14,168,1.),(174,342,2.3))
for a0,a1,ph in PA:
    Lf=lambda u:.625+.020*math.cos(u*4+ph);ev=lambda q,a:-.008+.135*q**1.05;drape(b,at,yb-.022,a0,a1,Lf,ev,pl(ph),'caftan',wj,56,16,t=.006)
    Q=[];N_=[]
    for i in range(57):a=a0+(a1-a0)*i/56;p,d=at(a);Q.append(p+d*(ev(.972,a)+pl(ph)(i/56,.972)+.0005)+A([0,yb-.022-p[1]-.975*Lf(i/56*2-1),0]));N_.append(d)
    V,F=strap(Q,.026,.008,A(N_));b.add(V,F,'galon',wj,1,70)
    for i,a in((0,a0),(1,a1)):
        p,d=at(a);Q=[p+d*(ev(t,a)+pl(ph)(i,t)+.0005)+A([0,yb-.022-p[1]-t*Lf(i*2-1),0]) for t in np.linspace(.02,.99,14)];V,F=strap(Q,.024,.009,A([d]*14));b.add(V,F,'galon',wj,1,70)
# ---- tassettes : six panneaux de lamelles jusqu'à mi-cuisse
def pan_(ac,larg):
    def f(u,v): # v : 0 en haut, négatif vers le bas (m)
        a=ac+(u/100)*larg/2;p,n=bas_c(a);d=-v;return p+n*(.030+.26*d+.10*d*d)+A([0,-.040-d,0])
    return f
for ac,lg,N_,bn in((36,46,5,'L'),(-40,46,5,'R'),(88,44,6,'L'),(-92,44,6,'R'),(140,46,5,'L'),(-144,46,5,'R')):
    f=pan_(ac,lg);w=(lambda P,W,ix,bn=bn:(W.__setitem__((slice(None),ix['root']),.5),W.__setitem__((slice(None),ix['upperleg01.'+bn]),.5)))
    G_=A([f(u,v) for u in np.linspace(-100,100,9) for v in np.linspace(.005,-.056*N_-.012,6)]);V,F=bl(G_,[(i*6+j,(i+1)*6+j,(i+1)*6+j+1,i*6+j+1) for i in range(8) for j in range(5)],[sol(.005)]);b.add(V,F,'cuir_r',w)
    for i in range(N_):rang(f,np.linspace(-92,92,7),-.026-.056*i,.032,.054,w,bas='laniere' if i%2 else 'laniere2')
# ---- écharpe de taille, ceinturons, passants
for k in range(5):
    q=[]
    for a in np.linspace(0,360,49):p,n=bas_c(a);q.append(p+n*(.010+.006*math.sin(a*.09+k*2))+A([0,-.012+k*.021+.010*math.sin(math.radians(a)*1+k*.9),0]))
    V,F=sweep(q,.0150,.0125,7,up=(0,1,0));b.add(V,F,'echarpe','root' if k<3 else 'spine05',1,60)
def ceint(dy,am_,ph,h_,m,of):
    g=lambda a:(lambda p,n:(p+n*of+A([0,dy+am_*math.cos(math.radians(a-ph)),0]),n))(*bas_c(a));q=[g(a) for a in np.linspace(0,360,61)];V,F=strap([x[0] for x in q],h_,.006,A([x[1] for x in q]));b.add(V,F,m,'root');return g
c1=ceint(.022,.0,0,.034,'cuir_r',.034);c2=ceint(-.030,-.030,90,.030,'cuir_c',.038)
for a in range(0,360,14):p,n=c1(a);v,f=lathe([(.0075,0),(.0075,.003),(.0035,.006)],8);b.add(place(v,p+n*.003,y=n),f,'bronze','root')
for g,a in((c1,8),(c2,20)):
    p,n=g(a);v,f=torus(.026,.0050,20,6);b.add(place(v*A([1,1,.9]),p+n*.006,y=n,z=(0,1,0)),f,'bronze','root',1,80);v,f=box(.006,.046,.006,.001);b.add(place(v,p+n*.009,z=n,y=(.2,1,0)),f,'acier','root')
    V,F=strap(crv([p+n*.006+A([-.01,-.01,0]),p+n*.030+A([-.03,-.10,0]),p+n*.055+A([-.028,-.27,0]),p+n*.075+A([-.036,-.38,0])],12),.022,.005,A([n]*12));b.add(V,F,'cuir_c',wj);v,f=slab([(-.011,-.016),(.011,-.016),(.011,.016),(-.011,.016)],.006);b.add(place(v,p+n*.077+A([-.036,-.385,0]),z=n,y=(0,1,0)),f,'bronze',wj)
# ---- épaules : grands pans de lamelles rigides, coiffés d'un disque
for s,e in both:
    a0,a1=J['upperarm01.'+e],J['lowerarm01.'+e];d=nz(a1-a0);o=nz(A([s,.80,0])-d*(A([s,.80,0])@d));xw=np.cross(o,-d);Ln=np.linalg.norm(a1-a0);ro=(b.bvh.ray_cast(Vector(a0+d*.03),Vector(o))[3] or .07)+.050
    if s<0:pass
    def f(u,v,a0=a0,d=d,o=o,xw=xw,ro=ro):x=u/100;return a0+d*(-.035-v)+o*(ro-.050*x*x+.030*(-v)-.03*float(ss(.05,0,-v)))+xw*(x*(.118+.02*(-v)))
    if s>0:
        bn='upperarm01.'+e;G_=A([f(u,v) for u in np.linspace(-104,104,9) for v in np.linspace(.0,-.335,7)]);V,F=bl(G_,[(i*7+j,(i+1)*7+j,(i+1)*7+j+1,i*7+j+1) for i in range(8) for j in range(6)],[sol(.007)]);b.add(V,F,'cuir_r',bn)
        for i in range(6):
            for k,u in enumerate(np.linspace(-90,90,8)):
                p=f(u,-.030-.055*i);n=nz(o-xw*(-.9*u/100)*1.0);q=plaque(.034,.056);M=lambda P:place(np.asarray(P),p+n*(.0055+.0012*(k%2)),z=n,y=-d);b.add(M(q[0]),q[1],'lamelle' if i<5 else 'bronze',bn,1,25)
                for z_ in(-1,1):x=z_*.0058;b.add(M([(x-.0015,-.018,.0025),(x+.0015,-.018,.0025),(x+.0015,.003,.0025),(x-.0015,.003,.0025)]),[(0,1,2,3)],'fente',bn,1,20)
            Q=[f(u,-.030-.055*i-.033)+nz(o+xw*.9*u/100)*.005 for u in np.linspace(-102,102,9)];V,F=strap(Q,.016,.005,A([nz(o+xw*.9*u/100) for u in np.linspace(-102,102,9)]));b.add(V,F,'laniere' if i%2 else 'laniere2',bn,1,50)
        c=f(0,-.030)+o*.012;M=lambda VF:(place(VF[0],c,y=o,z=-d),VF[1]);b.add(*M(lathe([(.058,-.003),(.060,.002),(.056,.007),(.040,.009),(.030,.019),(.014,.026),(.002,.028)],28)),'fer',bn,1,28);b.add(*M((torus(.056,.0035,28,6)[0]+A([0,.005,0]),torus(.056,.0035,28,6)[1])),'bronze',bn,1,80)

    # canons d'avant-bras en fer, gants
    w1=J['wrist.'+e];f_=nz(w1-a1);ob=-b.hand[e]['n'];ob=nz(ob-f_*(ob@f_));V,F=b.shell(a1,w1,ob,(-84,84),(lambda u:.40+.05*u*u,lambda u:.98-.05*u*u),off=lambda u,v:.021+.006*np.exp(-(u/.12)**2),n=(20,10),smooth=1.8,mods=[sol(.006),bev(.002,1)]);b.add(V,F,'fer','lowerarm01.'+e);g=b.grid;V,F=sweep(np.r_[g[:,0],g[-1,1:],g[::-1,-1][1:],g[0,::-1][1:]],.0050,n=5,up=ob);b.add(V,F,'bronze','lowerarm01.'+e,1,70)
    for t in(.52,.82):V,F=b.shell(a1,w1,ob,(-180,180),(t,t+.07),off=.0245,n=(22,1),wrap=True,mods=[sol(.0035)]);b.add(V,F,'cuir_c','lowerarm01.'+e)
    h=b.hand[e];v,f=box(.076,.068,.008,.003,.9,2);b.add(place(v,(w1+h['c'])/2-h['n']*.028+h['d']*.014,z=-h['n'],y=h['d']),f,'fer','wrist.'+e)
    for i in range(2,6):p0,p1=J[f'finger{i}-1.{e}'],J[f'finger{i}-2.{e}'];v,f=box(.020,.032,.007,.0025,.85);b.add(place(v,p0*.62+p1*.38-h['n']*.0145,z=-h['n'],y=p1-p0),f,'fer',f'finger{i}-1.{e}')
# ---- jambes : bottes de cuir souple à bout relevé, éclisses de fer
for s,e in both:
    k,a=J['lowerleg01.'+e],J['foot.'+e];fm=(b.W[:,b.idx['foot.'+e]]>.4);fv=b.V[fm];cx=(fv[:,0].min()+fv[:,0].max())/2;z0,z1=fv[:,2].min(),fv[:,2].max()
    bottine(b,e,a,k,None,cx,z0-.004,z1+.006,'cuir_c','gomme',haut=.60,l=1.08,bout=1.,oct=.0085)
    V,F=b.shell(k,a,fw,(-180,180),(lambda u:.30+.03*math.cos(u*math.pi),lambda u:.37+.03*math.cos(u*math.pi)),off=.030,n=(26,2),wrap=True,smooth=1.5,mods=[sol(.007),bev(.002,1)]);b.add(V,F,'cuir_r','lowerleg01.'+e)
    for i in range(-2,3):V,F=b.shell(k,a,fw,(i*30-11,i*30+11),(lambda u:.40+.02*u*u,lambda u:.80-.03*u*u),off=lambda u,v:.024+.004*(1-u*u),n=(4,5),smooth=1,mods=[sol(.005),bev(.0015,1)]);b.add(V,F,'fer','lowerleg01.'+e)
    for t in(.46,.70):V,F=b.shell(k,a,fw,(-180,180),(t,t+.045),off=.0325,n=(24,1),wrap=True,smooth=1.5,mods=[sol(.004)]);b.add(V,F,'cuir','lowerleg01.'+e)
# ---- tête : calotte, masque de fer poli à visage humain
head(sdf(lambda P:smin(S.ell(P,(0,.02,-.022),(.082,.105,.096)),S.ell(P,(0,-.085,-.010),(.060,.06,.064)),.05),(-.11,-.17,-.14),(.11,.15,.11),.011,.7),'noir')
def visage(P):
    x=np.stack([np.abs(P[...,0]),P[...,1],P[...,2]],-1);d=S.ell(x,(0,-.014,.010),(.084,.122,.088));d=smin(d,S.ell(x,(.046,-.026,.064),(.030,.024,.026)),.024)
    d=smin(d,S.cap(x,(.010,.018,.106),(.072,.047,.070),.0125,.0095),.011)                          # arcades, froncées
    d=smin(d,S.cap(x,(0,.024,.098),(0,-.030,.122),.0075,.0125),.013);d=smin(d,S.ell(x,(.012,-.034,.110),(.009,.0078,.010)),.007)
    d=smin(d,S.ell(x,(0,-.104,.066),(.033,.024,.030)),.03);d=smin(d,S.cap(x,(0,-.0700,.0985),(.018,-.0715,.092),.0052,.0025),.006);d=smin(d,S.cap(x,(0,-.0800,.0965),(.014,-.0790,.091),.0058,.003),.006)   # menton, lèvres
    d=smax(d,-S.ell(x,(.035,.004,.112),(.026,.0155,.026)),.010)
    d=smax(d,-np.maximum(S.cap(x*A([1,1,0]),(.0220,.0005,0),(.0485,.0095,0),.0098,.0066),-(P[...,2]-.03)),.002)                                          # yeux ouverts
    return np.maximum(np.maximum(d,-d-.006),-.018-P[...,2])
MF=sdf(visage,(-.12,-.15,-.03),(.12,.13,.15),.0036,.36);head(MF,'argent',1,60);on=surface_(MF)
for s in(1,-1):
    v,f=ball(.0215,14,9);head((v*A([1.3,.85,.5])+A([s*.035,.0045,.0675]),f),'noir',1,80);v,f=ball(.0052,12,8,(1.,1.,.6));head((v+A([s*.0345,.0035,.0800]),f),'lueur',1,80)
    q=[on(s*x,y,.0008) for x,y in((.008,.020),(.024,.031),(.046,.043),(.068,.050))];head(sweep(crv(q,14),.0046*np.sin(np.linspace(.35,3.0,14))**.7,.0026,6,up=(0,0,1)),'bronze',1,70)
    # moustache en relief, pointes relevées
    q=[on(s*x,y,.0020) for x,y in((.003,-.0520),(.016,-.0555),(.032,-.0630),(.048,-.0660),(.060,-.0590))];q=crv(q+[q[-1]+A([s*.006,.010,.003]),q[-1]+A([s*.004,.018,.003])],22);t=np.linspace(0,1,22);head(sweep(q,.0080*np.minimum(1,t*5+.4)*(1-t**2.0)+.0006,.0060*(1-t**2)+.0006,7,up=(0,0,1)),'argent',1,70)
    q=[on(s*x,y,.001) for x,y in((.006,-.054),(.022,-.0605),(.040,-.0660),(.054,-.0635))];head(sweep(q,.0011,.0030,4,up=(0,0,1)),'fente',1,70)
# bordure et charnière du masque
v,f=slab([(-.011,-.012),(.011,-.012),(.011,.008),(0,.018),(-.011,.008)],.006,[bev(.0015,1)]);head((v+on(0,.064,.006),f),'bronze');v,f=ball(.0065,8,6);head((v+on(0,.080,.010),f),'bronze')
# ---- casque : bandeau droit, tiare à huit pans creusés, hampe et crinière
yB=.056
def casq(a,v,e=0):
    m8=((a+math.pi/8)%(math.pi/4))-math.pi/8;fc=math.cos(math.pi/8)/math.cos(m8)*1.03;r=.075+.925*v**.80;fl=1-.055*math.cos(m8*8)*math.sin(v*math.pi)*.6;return A([math.sin(a)*(.106+e)*r*(1+(fc*fl-1)*min(1,2.2*(1-v)+.0)),yB+.040+.150*(1-v),math.cos(a)*(.121+e)*r*(1+(fc*fl-1)*min(1,2.2*(1-v)))-.004])
n,m=64,14;V=[casq(i/n*2*math.pi,j/m) for i in range(n) for j in range(m+1)]+[A([math.sin(i/n*2*math.pi)*.106,yB-.004,math.cos(i/n*2*math.pi)*.121-.004]) for i in range(n)];F=[(i*(m+1)+j,i*(m+1)+j+1,((i+1)%n)*(m+1)+j+1,((i+1)%n)*(m+1)+j) for i in range(n) for j in range(m)]+[(i*(m+1)+m,n*(m+1)+i,n*(m+1)+(i+1)%n,((i+1)%n)*(m+1)+m) for i in range(n)];head(bl(V,F,[sol(.004,-1)]),'argent',1,20)
for y,r_ in((yB-.002,.0040),(yB+.040,.0034)):head(sweep([(math.sin(a)*.1085,y,math.cos(a)*.1235-.004) for a in np.linspace(0,2*math.pi,49)],r_,n=6),'bronze',1,70)
for k in range(8): # larmes embouties
    a=k*math.pi/4;q=[casq(a,v,.0008) for v in np.linspace(.42,.90,10)];d_=A([math.sin(a),.55,math.cos(a)]);head(sweep(q,.0170*np.sin(np.linspace(.12,3.0,10)**1.0)*np.linspace(.35,1.1,10),.0042,8,up=d_),'fer',1,60);q=[casq(a+math.pi/8,v,.0010) for v in np.linspace(.03,.98,10)];head(sweep(q,.0022,.0018,5,up=A([math.sin(a+math.pi/8),.5,math.cos(a+math.pi/8)])),'bronze',1,70)
yt=yB+.186;v,f=lathe([(.0135,0),(.0165,.004),(.0135,.010),(.0070,.014),(.0062,.050),(.0100,.054),(.0100,.060),(.0055,.064),(.0048,.112),(.0085,.116),(.0075,.126),(.0015,.134)],14);head((v+A([0,yt,-.004]),f),'argent',1,35)
ytt=yt+.118;ex=os_armes(b,.033,.03)+robe_os(yb,.60,ZC-RZ)+[('crin1','head',H([0,ytt,-.004])),('crin2','crin1',H([0,ytt-.06,-.09]))]
for i in range(64):
    a=R1.uniform(0,6.28);sp=R1.uniform(0,1);Lc=R1.uniform(.20,.34);q=[]
    for v in np.linspace(0,1,10):q.append(A([-.055*math.sin(v*1.7)+math.sin(a)*(.004+.030*sp*math.sin(v*2.4))+.010*math.sin(v*6+a)*v,ytt+.018*math.sin(min(1,v*3)*3.14)-Lc*v**1.5,-.004-.070*math.sin(min(1,v*1.5)*1.57)-.020*v+math.cos(a)*(.004+.026*sp*math.sin(v*2.4))]))
    t=np.linspace(0,1,10);w=R1.uniform(.0050,.0085)*(1-t**3)+.0004;V,F=sweep(H(q),w,w*.5,4,up=(0,1,.2));b.add(V,F,'crin',lambda P,W,ix:(W.__setitem__((slice(None),ix['crin1']),ss(hc[1]+.25,hc[1]+.38,P[:,1])+1e-3),W.__setitem__((slice(None),ix['crin2']),1-ss(hc[1]+.25,hc[1]+.38,P[:,1]))),.75+.3*R1.rand(),80)
# ---- camail : côtés, nuque et gorge
V=[];F=[];n,m=64,9
for i in range(n+1):
    a=i/n*2*math.pi;f_=float(ss(.50,.74,math.cos(a)));d=A([math.sin(a),0,math.cos(a)]);p0=A([math.sin(a)*(.104-.012*float(ss(-.2,.4,math.cos(a)))),yB,math.cos(a)*.117-.006])*(1-f_)+A([math.sin(a)*.066,-.112,.022+math.cos(a)*.058])*f_;p0=H(p0);ye=yn-.075-.05*max(0,math.cos(a));p1=A([math.sin(a)*(.150-.030*float(ss(-.3,.3,math.cos(a)))),ye,ZC*.35+math.cos(a)*(.135+.035*max(0,math.cos(a)))])
    for j in range(m+1):t=j/m;av=float(ss(-.35,.25,math.cos(a)));q=p0*(1-t)+p1*t+d*(.026*math.sin(t*math.pi)*(1-av)+.005*math.sin(i*1.3)*t);cou=1-av*(.34*math.sin(min(1,t*1.15)*math.pi)**1.0*abs(math.sin(a)));q[0]*=cou;V.append(q)
for i in range(n):
    for j in range(m):F.append((i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1))
V,F=weld(V,F);v,f=bl(V,F,[sol(.003)]);b.add(v,f,'maille',lambda P,W,ix:(W.__setitem__((slice(None),ix['head']),ss(yn-.02,yn+.11,P[:,1])),W.__setitem__((slice(None),ix['spine01']),1-ss(yn-.02,yn+.11,P[:,1]))),1,70)
# ---- col de fourrure : un boudin épais, hérissé de touffes courtes
Q=[A([math.sin(math.radians(a))*.185,yn+.020-.055*max(0,math.cos(math.radians(a)))-.012*max(0,-math.cos(math.radians(a))),ZC*.4-.010+math.cos(math.radians(a))*.150]) for a in np.linspace(48,312,40)]
rr=.050*np.sin(np.linspace(.35,math.pi-.35,40))**.5;V,F=sweep(Q,rr*1.05,rr*.85,10,up=(0,1,0));nn_=normals(V,F);V=V+nn_*(.010*noise(V,34))[:,None];b.add(V,F,'fourrure','spine01',.8,60)
Q=A(Q);TQ=nz(np.gradient(Q,axis=0))
for i in range(430):
    k=R1.randint(1,39);c=Q[k]+TQ[k]*R1.uniform(-.012,.012);x=nz(np.cross((0,1,0),TQ[k]));x=x if x@(c-A([0,c[1],ZC*.4]))>0 else -x;t_=R1.uniform(-.9,2.6);o=nz(x*math.cos(t_)+A([0,1,0])*math.sin(t_));p=c+o*rr[k]*.85;d=nz(o*.75+A([0,-.75,0])+x*.35+A(R1.normal(size=3))*.25);Lp=R1.uniform(.032,.062);t=np.linspace(0,1,4);q=[p+d*Lp*u+A([0,-.012*u*u,0]) for u in t];w=R1.uniform(.007,.012)*(1-t**1.4)+.0004;V,F=sweep(q,w,w*.6,4,up=o);b.add(V,F,'fourrure','spine01',R1.uniform(.6,1.35),50)
# ---- hanche droite : porte-chargeurs moderne ; gauche : sabre au fourreau, dague
p,n=c2(-96);up=nz(A([-.02,1,-.12]))
for x in(-.050,0,.050):
    M=lambda P,x=x:place(np.asarray(P)+A([x,0,0]),p+n*(.044)+A([0,-.080,0]),y=up,z=n);v,f=box(.046,.120,.052,.006,1,2);b.add(M(v),f,'cuir','root');v,f=box(.050,.018,.056,.003,1,1);b.add(M(v+A([0,.050,0])),f,'laniere2','root');v,f=box(.050,.012,.056,.003,1,1);b.add(M(v+A([0,-.045,0])),f,'bronze','root')
    for (v,f),m_ in chargeur(.205,.028,.046,.32):b.add(M(v+A([0,.052,0])),f,m_,'root',1,40)
for a in(128,146,164):
    p,n=c1(a);v,f=box(.040,.090,.036,.005,1,2);b.add(place(v,p+n*.026+A([0,-.035,0]),y=(0,1,0),z=n),f,'cuir','root')
    for (v,f),m_ in chargeur(.15,.024,.030,.3):b.add(place(v,p+n*.026+A([0,.008,0]),y=(0,1,0),z=n),f,m_,'root',1,40)
p,n=c1(30);M=lambda P:place(rot(np.asarray(P),(0,0,1),-28),p+n*.024+A([0,.030,0]),y=(0,1,0),z=n)
for (v,f),m_ in couteau(.17,.032):b.add(M(v),f,'cuir_c' if m_=='cuir' else 'bronze' if m_!='gomme' else 'noyer','root',1,45)
def lameS(L,cb,w0,w1,ep=.0052):
    V=[];F=[];N=36
    for i in range(N):
        t=i/(N-1);y=t*L;c=-cb*t**2.2;w=w0+(w1-w0)*ss(.58,.72,t);k_=(1-ss(.82,1.,t)*.98);cc=c-w*(1-k_)*.55;V+=[(0,y,cc+w*k_),(ep*(1-.35*t),y,cc+w*.10*k_),(ep*.85*(1-.35*t),y,cc-w*.86*k_),(0,y,cc-w*k_),(-ep*.85*(1-.35*t),y,cc-w*.86*k_),(-ep*(1-.35*t),y,cc+w*.10*k_)]
    for i in range(N-1):
        for j in range(6):F.append((i*6+j,i*6+(j+1)%6,(i+1)*6+(j+1)%6,(i+1)*6+j))
    return A(V),F+[(5,4,3,2,1,0),tuple((N-1)*6+i for i in range(6))]
bm=lambda V:main_(b,'R',A(V),.033);wr='armeR';V,F=lameS(.96,.150,.0270,.0360);b.add(bm(V+A([0,.085,0])),F,'lame',wr,1,16)
for s in(1,-1):V,F=sweep([(s*.0040,.10+.50*t,-.150*(t*.52)**2.2-.008) for t in np.linspace(0,1,12)],.0012,.0032,4,up=(1,0,0));b.add(bm(V),F,'fente',wr,1,60)
V,F=sweep(crv([(0,.066,-.094),(0,.074,-.048),(0,.077,0),(0,.074,.048),(0,.084,.094)],16),[.011]+[.0072]*14+[.011],None,7,up=(1,0,0));b.add(bm(V),F,'bronze',wr,1,60)
for z,y in((-.096,.066),(.096,.085)):v,f=ball(.0130,9,7);b.add(bm(v+A([0,y,z])),f,'bronze',wr)
v,f=slab([(-.011,-.034),(.011,-.034),(.015,0),(.009,.040),(0,.056),(-.009,.040),(-.015,0)],.020,[bev(.002,1)]);b.add(bm(v[:,[2,1,0]]+A([0,.080,0])),[q[::-1] for q in f],'bronze',wr)
V,F=sweep(crv([(0,.066,0),(0,.0,.0),(0,-.052,.005),(0,-.084,.024)],14),.0140,.0180,10,up=(0,0,1));b.add(bm(V),F,'cuir_c',wr,1,60);v,f=ball(.0205,12,8,(.85,1,1.15));b.add(bm(v+A([0,-.094,.030])),f,'bronze',wr)
for i in range(8):v,f=torus(.0175,.0015,14,4);b.add(bm(v*A([.86,1,1.06])+A([0,-.050+i*.0145,.003*(i<2)])),f,'bronze',wr,1,80)
c96(b,'L')
p,n=c2(96);ax=nz(A([.03,-.60,-.80]));y0=p+n*.050+A([0,-.01,.09]);q=[y0+ax*(t*.98)+A([0,.135*t**2.2,0]) for t in np.linspace(0,1,20)];V,F=sweep(q,np.r_[.0165,np.full(18,.0155),.012],np.r_[.036,np.full(12,.034),np.linspace(.035,.041,6),.026],12,up=n);b.add(V,F,'cuir_c','root',1,50)
for j in(0,5,11,18):d_=nz(A(q[min(19,j+1)])-A(q[max(0,j-1)]));hh=.0375 if j<12 else .044;v,f=lathe([(.0172,-.016),(.0185,-.012),(.0185,.012),(.0172,.016)],14,1,hh/.0172);b.add(place(v,A(q[j]),y=d_,x=n),f,'bronze','root')
# ---- porte-chargeurs moderne sanglé sur les lamelles
def pl_(x,y,z=0.):
    a=float(np.interp(x,[coffre(q,y)[0] for q in range(-80,81,2)],range(-80,81,2)));p,n=nrm(coffre,a,y);return p+n*(.019+z),n
yM=yb+.215
v=[];nn=[]
for y,h_ in((yM-.045,.022),(yM+.030,.022)):
    q=[pl_(x,y) for x in np.linspace(-.195,.195,17)];V,F=strap([c[0] for c in q],h_,.005,A([c[1] for c in q]));b.add(V,F,'toile_m','spine03')
for i,x in enumerate((-.150,-.090,-.030,.030,.090,.150)):
    p,n=pl_(x,yM);M=lambda P:place(np.asarray(P),p,y=(0,1,0),z=n);v,f=box(.052,.105,.040,.005,.98,2);b.add(M(v+A([0,-.005,.022])),f,'toile_m','spine03');v,f=box(.055,.014,.044,.002,1,1);b.add(M(v+A([0,.030,.022])),f,'cuir_c','spine03');v,f=box(.014,.085,.003,.0008);b.add(M(v+A([0,-.005,.0435])),f,'cuir_c','spine03')
    for (v,f),m_ in chargeur(.170,.028,.032,.28):b.add(M(v+A([0,.045,.022])),f,m_,'spine03',1,40)
for s_ in(1,-1): # bretelles du porte-chargeurs, croisées vers les épaules
    q=[];N_=[]
    for k in range(14):t=k/13;p,n=pl_(s_*(.135-.035*t),yM+.030+t*(yn-.105-yM-.030),.002);q.append(p);N_.append(n)
    V,F=strap(q,.034,.005,A(N_));b.add(V,F,'toile_m','spine01');p,n=q[8],N_[8];v,f=box(.042,.024,.010,.002);b.add(place(v,p+n*.004,y=(0,1,0),z=n),f,'acier','spine01')
p,n=pl_(-.085,yM+.165,.004)
for (v,f),m_ in couteau(.135,.026):b.add(place(rot(A(v)*A([1,-1,1]),(0,0,1),-10),p+n*.006+A([0,.0,0]),y=(0,1,0),z=n),[q_[::-1] for q_ in f],m_ if m_!='cuir' else 'toile_m','spine01',1,40)
# ---- demi-cape : moitié droite du dos, jusqu'aux fesses
nx,ny=30,20;V=[];yT=yn+.020;yF=yb-.215
for i in range(nx+1):
    u=i/nx # 0 = milieu du dos, 1 = devant de l'épaule droite
    for j_ in range(ny+1):
        t=j_/ny;a=math.radians(176+u*(104-46*float(ss(.02,.40,t))));e_=math.sin(u*math.pi);dx,dz=math.sin(a),math.cos(a);bz_=ZC-RZ*.98
        top=A([dx*(.150+.060*u),yT-.030*u*u+.022*math.sin(u*math.pi),ZC*.4-.01+dz*.150])
        ep_=float(ss(0,.24,t));rx=RX*1.12+.075*e_+.095*t;rz=RZ*1.02+.062+.125*t**1.2
        L_=(yT-yF)*(1-.30*u**2.2);low=A([dx*rx*(1+.05*t)-.02*u,yT-.05-t*(L_-.05),ZC+dz*rz])
        fo=(.030*math.sin(u*21+.6)+.013*math.sin(u*43+t*2))*t**.7+.012*t;q=top*(1-ep_)+low*ep_;q=q+A([dx,0,dz])*fo;q[1]=min(q[1],yT-t*L_*.98+.03*(1-t));V.append(q)
F=[(i*(ny+1)+q,(i+1)*(ny+1)+q,(i+1)*(ny+1)+q+1,i*(ny+1)+q+1) for i in range(nx) for q in range(ny)]
wc=lambda P,W,ix:(W.__setitem__((slice(None),ix['cape1']),ss(yS-.10,yS+.10,P[:,1])+1e-3),W.__setitem__((slice(None),ix['cape2']),1-ss(yS-.10,yS+.10,P[:,1])))
ex+=[('cape1','spine01',A([-.10,yn,ZC-RZ])),('cape2','cape1',A([-.12,yS-.02,ZC-RZ-.06]))]
G_=A(V).reshape(nx+1,ny+1,3);v,f=bl(V,F,[sol(.005,0)]);b.add(v,f,'cape',wc,1,70)
for q in(G_[0],G_[-1],G_[:,-1]):
    N_=nz(np.gradient(q,axis=0));o_=nz(q-A([0,0,ZC])*1.-np.outer(q[:,1],[0,1,0]));V,F=strap(q,.022,.009,o_);b.add(V,F,'galon_c',wc,1,70)
p=G_[-1,1];c=A([-.120,yn-.045,ZC+RZ*.72]);v,f=lathe([(.026,-.002),(.028,.001),(.025,.005),(.014,.008),(.002,.013)],22);nq=nz(A([-.35,.35,1]));b.add(place(v,c,y=nq),f,'bronze','spine01',1,30);V,F=strap(crv([p,(p+c)/2+A([-.012,.018,.018]),c],10),.030,.007,A([nz(A([-.5,.5,.6]))]*10));b.add(V,F,'galon_c','spine01')
M_=dict(sangle=dict(c='#4a2b1a',r=.8,k='cuir'),toile_m=dict(c='#25282b',r=.9,k='tissu'),cape=dict(c='#5a1012',r=.85,k='tissu',ds=True),galon_c=dict(c='#7a5424',r=.6,k='soie',ds=True),caftan=dict(c='#1b2f42',r=.88,k='tissu',ds=True),tunique=dict(c='#8d8271',r=.92,k='soie',ds=True),bandes=dict(c='#4b4338',r=.9,k='soie'),braies=dict(c='#2f2723',r=.92,k='tissu'),galon=dict(c='#8c2016',r=.7,k='soie',ds=True),echarpe=dict(c='#8c6a2c',r=.8,k='soie'),laniere=dict(c='#7d5a26',r=.7,k='soie'),laniere2=dict(c='#93200f',r=.7,k='soie'),cuir=dict(c='#2a1c15',r=.58,k='cuir'),cuir_c=dict(c='#4b2b1a',r=.55,k='cuir'),cuir_r=dict(c='#4a1712',r=.6,k='cuir'),lamelle=dict(c='#5d6269',r=.36,m=.9,k='metal'),fente=dict(c='#141416',r=.9,ao=0),fer=dict(c='#3c4147',r=.42,m=.85,k='metal'),argent=dict(c='#62676e',r=.28,m=.95,k='metal',gros=9),acier=dict(c='#8a8f96',r=.3,m=.9,k='metal'),bronze=dict(c='#8a5d28',r=.42,m=.9,k='metal'),noir=dict(c='#0c0c0e',r=.95),gomme=dict(c='#16181b',r=.5,k='gomme'),lueur=dict(c='#3a0402',r=.08,e=[1,.022,.012],ao=0),maille=dict(c='#5a5e64',r=.4,m=.85,k='maille',ds=True),
 fourrure=dict(c='#4a3d34',r=.92,k='fourrure',aok=.5),crin=dict(c='#b01a16',r=.6,k='soie',aok=.4),arme_noir=dict(c='#141619',r=.42,m=.5,k='metal'),arme_acier=dict(c='#454b53',r=.32,m=.9,k='metal'),noyer=dict(c='#5a3019',r=.45,k='bois'),lame=dict(c='#b8bdc4',r=.18,m=.95))
g=[[12,28,20],[60,76,50]];pose=dict(y=-.040,rot=dict(root=[1,-10,0],spine05=[0,3,0],spine03=[-2,4,0],spine01=[-2,5,0],neck01=[5,3,0],head=[9,4,-2]),aim={'clavicle_L':['upperarm01_L',[1,.10,0]],'clavicle_R':['upperarm01_R',[-1,.10,0]],'upperarm01_L':['lowerarm01_L',[.80,-1,-.06]],'lowerarm01_L':['wrist_L',[.16,-.76,.72]],'upperarm01_R':['lowerarm01_R',[-.86,-1,-.02]],'lowerarm01_R':['wrist_R',[-.28,-.86,.50]]},pieds=dict(L=dict(x=.26,z=.12,yaw=24),R=dict(x=-.27,z=-.08,yaw=-32)),main=dict(R=dict(d=[.02,-.88,-.22],up=[-.42,-.30,.86],poing=[g[1],g[1]]),L=dict(d=[.02,-.56,.83],up=[.1,.83,.56],poing=g)))
if __name__=='__main__':b.export('out/cuman.glb',M_,ex,meta=dict(pose=pose,pts=dict(lame=['armeR',bm([[0,.12,0]])[0].tolist(),bm([[0,1.03,-.15]])[0].tolist()],canon=bouche(b))))
