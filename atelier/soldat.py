# Le tireur : un soldat pétrifié, capote, casque à cimier, masque à gaz et long fusil.
from kit import *
from corps import *
b=homme(.35,.3,ech=.985,jambes=1.05);J=b.J;l=b.lk;hc=b.hc;yb=J['root'][1]+.06;yn=J['neck01'][1]
H=lambda P:np.asarray(P)*1.10+hc+A([0,.004,-.010])
def head(VF,mat,cr=38):b.add(H(VF[0]),VF[1],mat,'head',1,cr)
V,F=b.region((l['finger']+l['wrist'])>.35,.003,[]);V,F=bl(V,F,[dec(.45)]);b.add(V,F,'pierre')
co=(l['head']<.5)&(l['finger']<.3)&(l['wrist']<.6)&(l['foot']<.5)
V,F=b.region(co,lambda V:.016+.006*noise(V,5),[],plis(b,1.5));V,F=bl(V,F,[dec(.5)]);b.add(V,F,'capote')
at=anneau(b,yb,.030,.050,.010,'cuir','root');v,f=box(.07,.058,.014,.004);p,n=at(0);b.add(v+p,f,'pierre','root')
drape(b,at,yb,14,346,lambda u:.60+.05*math.sin(u*11)-.10*max(0,abs(u)-.9)*10,lambda q,a:.004+.11*q,lambda i,q:.013*q**.7*(math.sin(i*2*math.pi*13)+.4*math.sin(i*2*math.pi*6)),'capote',jupe(b,yb,.95,.6,.05),84,9,t=.007)
for a in(34,60,-34,-60,150,-150):
    p,n=at(a);v,f=box(.062,.080,.038,.007);b.add(place(v,p+n*.018-A([0,.012,0]),y=(0,1,0),z=n),f,'cuir','root')
# baudrier, sac roulé
q=[A([.13,yn-.03,.0]),A([.10,yn-.07,.10]),A([.0,yb+.24,.17]),A([-.10,yb+.10,.15]),A([-.17,yb+.02,.04])];b.add(*strap(crv(q,18),.040,.007,nz(crv(q,18)*A([1,0,1])+A([0,.0,.03]))),'cuir','spine03',1,40)
v,f=box(.30,.26,.12,.03,1,3);b.add(v+A([0,yn-.19,-.215]),f,'capote','spine01');v,f=lathe([(.045,-.19),(.055,-.17),(.055,.17),(.045,.19)],14);b.add(rot(v,(0,0,1),90)+A([0,yn-.03,-.225]),f,'cuir','spine01')
# épaules, col, jambières et bottes
for s,e in((1,'L'),(-1,'R')):
    a0,a1=J['upperarm01.'+e],J['lowerarm01.'+e];d=nz(a1-a0);o=nz(A([s,.8,0])-d*(A([s,.8,0])@d));V,F=b.shell(a0-d*.05,a1,o,(-85,85),(.02,.42),off=lambda u,v:.036+.02*np.sin(np.pi*v),n=(16,7),smooth=2,mods=[sol(.007),bev(.003,1)]);b.add(V,F,'pierre','upperarm01.'+e)
    k,a=J['lowerleg01.'+e],J['foot.'+e]
    for i in range(6):V,F=b.shell(k,a,(0,0,1),(-180,180),(.22+i*.115,.33+i*.115),off=.020+.003*(i%2),n=(20,1),wrap=True,smooth=1,mods=[sol(.004)]);b.add(V,F,'cuir','lowerleg01.'+e)
    fm=(b.W[:,b.idx['foot.'+e]]>.4);fv=b.V[fm];cx=(fv[:,0].min()+fv[:,0].max())/2;bottine(b,e,a,k,None,cx,fv[:,2].min()-.004,fv[:,2].max()+.004,'cuir','cuir',haut=.22,oct=.011,ratio=.4)
V,F=sweep(crv([(.10,yn+.0,-.06),(.115,yn+.03,.02),(.05,yn+.01,.10),(0,yn-.02,.115),(-.05,yn+.01,.10),(-.115,yn+.03,.02),(-.10,yn+.0,-.06),(0,yn+.04,-.10),(.10,yn,-.06)],36),.026,.034,8);b.add(V,F,'capote','spine01',1,60)
# tête : cagoule, masque, optiques, casque à cimier
head(sdf(lambda P:smin(S.ell(P,(0,.01,-.01),(.088,.115,.1)),S.ell(P,(0,-.085,-.005),(.066,.06,.07)),.05),(-.11,-.17,-.14),(.11,.15,.13),.012,.6),'cuir')
head(sdf(lambda P:smax(smin(S.ell(P,(0,-.030,.030),(.086,.100,.080)),S.ell(P,(0,-.070,.090),(.040,.040,.050)),.03),-np.minimum(S.ell(P,(.038,.004,.112),(.030,.029,.020)),S.ell(P,(-.038,.004,.112),(.030,.029,.020))),.006),(-.11,-.15,-.03),(.11,.09,.16),.007,.5),'pierre')
for s in(1,-1):
    ax=nz(A([s*.25,-.02,.96]));o=A([s*.038,.004,.092]);head((place(lathe([(.026,-.004),(.033,-.003),(.034,.010),(.027,.014)],20,cap=False)[0],o,y=ax),lathe([(1,0)]*4,20,cap=False)[1]),'cuir');v,f=lathe([(.026,.004),(.018,.009),(.004,.011)],18);head((place(v,o,y=ax),f),'lueur',80)
va=nz(A([0,-.45,.9]));v,f=lathe([(.030,-.01),(.036,0),(.036,.030),(.030,.036),(.012,.036)],18);head((place(v,A([0,-.078,.128]),y=va),f),'cuir')
V,F=lathe([(.150,.030),(.142,.036),(.120,.050),(.116,.085),(.098,.125),(.062,.150),(.004,.160)],28,1.0,1.16);head((A(V)+A([0,-.012,.004]),F),'pierre',35);P=[(0,.148+.012*math.sin(t*math.pi)-.05*(abs(t-.5)*2)**2.4,.125-.25*t) for t in np.linspace(0,1,14)];head(sweep(P,.007,.020,6,up=(0,1,0)),'pierre',40)
# fusil : tenu par la main droite, canon devant
h=b.hand['R'];up=h['up'];d=h['d'];c=h['c']-d*.012+h['n']*.03;x=np.cross(up,-d);import json as _j
VV=A([[float(t) for t in L.split()[1:]] for L in open('/home/claude/ref/mosin.obj') if L[:2]=='v ']);print('fusil',VV.min(0),VV.max(0))
O=A([0,-.035,.10]);n0=len(b.parts);arme(b,'mosin',lambda P:(np.asarray(P)-O)@np.stack([x,up,-d])+c,'wrist.R',1.,.16)
for q in b.parts[n0:]:q[2]='bois' if q[2]=='noyer' else 'fer'
bouche_=(A([0,.02,VV[:,2].min()])-O)@np.stack([x,up,-d])+c
M_=dict(pierre=dict(c='#7d7a70',r=.95,k='tissu'),capote=dict(c='#5d5e58',r=.95,k='tissu',ds=True),cuir=dict(c='#403f3b',r=.9,k='tissu'),bois=dict(c='#4a3626',r=.8,k='bois'),fer=dict(c='#33363a',r=.5,m=.5,k='metal'),lueur=dict(c='#3a0402',r=.1,e=[1,.02,.01],ao=0))
if __name__=='__main__':b.export('out/soldat.glb',M_,meta=dict(pts=dict(canon=['wrist.R',bouche_.tolist(),d.tolist()])))
