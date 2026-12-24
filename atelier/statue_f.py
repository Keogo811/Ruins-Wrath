# Version féminine de la statue : chignon, diadème et péplos fendu, même pierre que l'homme.
from kit import *
from corps import *
b=femme();J=b.J;l=b.lk;hc=b.hc;yb=J['root'][1]+.07;yn=J['neck01'][1]
V,F=b.region(np.ones(len(b.V),bool),.002,[],None);V,F=bl(V,F,[dec(.42)]);b.add(V,F,'pierre','auto',1,50)
# corsage plissé, tenu aux épaules
bu=(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))>.55)&(b.V[:,1]<yn-.085)&(b.V[:,1]>yb-.05)
V,F=b.region(bu,.010,[sub(1),sol(.004)],lambda V:.0034*np.sin(V[:,0]*150+5*noise(V,6))*ss(.0,.12,yn-V[:,1])+.002*noise(V,20));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'pierre2','auto',1,60)
for s in(1,-1):
    q=[]
    for y,z in((yn-.12,1),(yn-.06,1),(yn-.015,1),(yn-.02,-1),(yn-.07,-1),(yn-.13,-1)):
        h=b.bvh.ray_cast(Vector((s*.095,y,.5*z)),Vector((0,0,-z)));q.append(A(h[0])+A([0,0,.008*z]) if h[0] else A([s*.095,y+.03,0]))
    V,F=sweep(gaussian_filter(crv(q,18),(1,0)),.022,.007,8,up=(0,0,1) if 0 else nz(crv(q,18)-A([s*.095,yn-.11,0])));b.add(V,F,'pierre2','spine01',1,60)
    v,f=lathe([(.016,-.004),(.017,.004),(.010,.009),(.003,.010)],12);b.add(place(v,q[1]+A([0,.012,.006]),y=(0,.35,1)),f,'pierre','spine01',1,40)
anneau(b,yb+.085,.012,.030,.007,'pierre','spine05');at=anneau(b,yb,.010,.03,.010,'pierre2','root')
# jupe longue, fendue sur la cuisse gauche
wj=jupe(b,yb,.95,.72,.05)
pl=lambda i,q:.012*q**.5*(math.sin(i*2*math.pi*21)+.45*math.sin(i*2*math.pi*9+q*2))
drape(b,at,yb,48,372,lambda u:.80+.05*math.sin(u*6)-.16*max(0,abs(u)-.86)/.14,lambda q,a:.012+.085*q**1.3,pl,'pierre2',wj,110,12,t=.005)
drape(b,at,yb,0,360,lambda u:.20+.045*math.sin(u*9+1),lambda q,a:.022+.045*q,lambda i,q:.009*q**.6*math.sin(i*2*math.pi*26+q),'pierre2','root',90,5,t=.005)
# coiffure : casque de cheveux ondulé, chignon, diadème
def chev(P):
    d=S.ell(P,(0,.022,-.016),(.083,.104,.103));d=smin(d,S.ell(P,(0,.030,-.118),(.044,.042,.040)),.012);d=smin(d,S.ell(P,(0,-.02,-.066),(.062,.06,.045)),.03);d=d+.0034*np.sin(P[...,1]*210+7*np.sin(P[...,0]*26)+P[...,2]*60)
    f=S.ell(P,(0,-.045,.098),(.066,.098,.066));return smax(d,-f,.012)
V,F=sdf(chev,(-.11,-.10,-.19),(.11,.15,.12),.0055,.5);b.add(V+hc,F,'pierre2','head',1,50)
P=[hc+A([math.sin(a)*.090,.066+.034*math.cos(a)**2*(math.cos(a)>0),math.cos(a)*.101-.010]) for a in np.linspace(-1.75,1.75,26)];V,F=sweep(P,.007,.004,6,up=(0,1,0));b.add(V,F,'pierre','head',1,50)
for i,a in enumerate(np.linspace(-.72,.72,5)):
    h=.046-.026*abs(a);p=hc+A([math.sin(a)*.091,.074+.034*math.cos(a)**2,math.cos(a)*.102-.012]);v,f=slab([(-.017,-.006),(.017,-.006),(.011,h*.55),(0,h),(-.011,h*.55)],.012,[bev(.002,1)]);b.add(place(v,p,y=(0,1,.05),z=(math.sin(a),0,math.cos(a))),f,'pierre','head',1,30)
# bandeau de pierre sur les yeux, noué derrière
P=[]
for a in np.linspace(-2.6,2.6,34):
    d=A([math.sin(a),0,math.cos(a)]);o=hc+A([0,-.008-.012*math.cos(a)*0,0]);h=b.bvh.ray_cast(Vector(o+d*.4),Vector(-d));P.append((A(h[0]) if h[0] and np.linalg.norm(A(h[0])-o)<.16 else o+d*.095)+d*(.006 if abs(a)<1.3 else .022))
P=gaussian_filter(A(P),(1.6,0));V,F=sweep(P,.021,.006,8,up=nz((P-hc)*A([1,0,1])));V,F=sweep(P,.006,.022,8,up=(0,1,0));b.add(V,F,'pierre2','head',1,50)
M_=dict(pierre=dict(c='#9a9486',r=.95,k='tissu'),pierre2=dict(c='#827b6d',r=.95,k='tissu',ds=True))
if __name__=='__main__':b.export('out/statuef.glb',M_)
