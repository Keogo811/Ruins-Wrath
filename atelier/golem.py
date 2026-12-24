# Golem : des blocs de colonnes et de roche tenus par une lueur, bras énormes, tête basse.
from kit import *
from corps import *
from scipy.spatial import ConvexHull
b=homme(.9,.4,ech=1.,jambes=.92);J=b.J;hc=b.hc;RS=np.random.RandomState(5)
def roche(c,r,bone,mat='pierre',ax=None,n=26,s=None,be=.012):
    P=nz(RS.normal(size=(n,3)));P=np.sign(P)*np.abs(P)**.62;P=P/np.abs(P).max(1,keepdims=True)**.55*(1-.16*RS.rand(n,1));h=ConvexHull(P);u=sorted(set(h.simplices.ravel()));m={k:i for i,k in enumerate(u)};F=[]
    for s_,e in zip(h.simplices,h.equations):
        a,b_,c_=P[s_];F.append(tuple(m[i] for i in (s_ if np.cross(b_-a,c_-a)@e[:3]>0 else s_[::-1])))
    V,F=bl(P[u]*A(r),F,[('DECIMATE',dict(decimate_type='DISSOLVE',angle_limit=.26)),bev(be,1,20)])
    if ax is not None:V=place(V,(0,0,0),y=ax)
    V=V+A(c);V=V+.012*noise(V,9)[:,None]*nz(V-A(c));b.add(V,F,mat,bone,1,24)
def seg(a,c,ks,bone,mats=('pierre','pierre2')):
    a,c=A(a),A(c)
    for i,(t,r) in enumerate(ks):roche(a+(c-a)*t,r,bone,mats[i%2],c-a)
# noyau rougeoyant, visible entre les blocs
R=J['root'];S1=J['spine01'];S3=J['spine03'];N=J['neck01']
v,f=ball(1,12,8,(.15,.26,.12));b.add(v+S3+A([0,.06,.02]),f,'lueur','spine03')
for e in'LR':
    for p,q,k in((f'upperarm01.{e}',f'lowerarm01.{e}',.055),(f'lowerarm01.{e}',f'wrist.{e}',.06),(f'upperleg01.{e}',f'lowerleg01.{e}',.07),(f'lowerleg01.{e}',f'foot.{e}',.055)):
        V,F=sweep([J[p],(J[p]+J[q])/2,J[q]],k,n=8);b.add(V,F,'lueur',p)
# bassin, ventre, poitrail
roche(R+A([0,.02,.0]),(.22,.13,.17),'root');roche(R+A([0,-.06,.09]),(.12,.12,.08),'root','pierre2');roche(R+A([0,-.05,-.10]),(.13,.11,.08),'root','pierre2')
roche(S3+A([.09,-.02,.06]),(.12,.10,.12),'spine05','pierre2');roche(S3+A([-.10,-.01,.05]),(.12,.11,.12),'spine05');roche(S3+A([0,.0,-.09]),(.17,.13,.11),'spine05')
roche(S1+A([.165,.03,.09]),(.22,.20,.18),'spine01');roche(S1+A([-.17,.04,.085]),(.21,.21,.19),'spine01','pierre2');roche(S1+A([0,.02,-.14]),(.31,.24,.17),'spine01');roche(N+A([.13,.05,-.09]),(.16,.13,.14),'spine01','pierre2');roche(N+A([-.13,.04,-.10]),(.17,.14,.13),'spine01');roche(S1+A([0,-.10,.13]),(.12,.09,.08),'spine01','pierre2')
# tambour de colonne incrusté dans le dos
v,f=lathe([(.115,0),(.115,.02),(.10,.035),(.10,.30),(.115,.315),(.115,.335)],14);b.add(place(v,N+A([.10,-.02,-.20]),y=(.35,1,-.45)),f,'marbre','spine01',1,30)
# tête : un bloc bas, une fente lumineuse
roche(hc+A([0,-.05,.03]),(.115,.12,.125),'head','pierre',None,30);roche(hc+A([0,.035,.055]),(.125,.045,.12),'head','pierre2',None,24);
for s in(1,-1):v,f=ball(.022,10,7,(1.3,.62,1));b.add(v+hc+A([s*.045,-.022,.142]),f,'lueur','head')
roche(hc+A([0,-.125,.085]),(.085,.05,.075),'head','pierre2')
for s,e in((1,'L'),(-1,'R')):
    a,k,w=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e];g=b.hand[e]
    roche(a+A([s*.07,.06,-.01]),(.22,.19,.20),'upperarm01.'+e,'pierre' if s>0 else 'pierre2');seg(a,k,((.42,(.105,.12,.105)),(.80,(.095,.09,.095))),'upperarm01.'+e)
    seg(k,w,((.10,(.115,.10,.12)),(.48,(.155,.15,.155)),(.88,(.145,.11,.145))),'lowerarm01.'+e)
    c=g['c'];roche(c+g['d']*.02,(.135,.15,.135),'wrist.'+e,'pierre',g['d']);
    for i,t in enumerate((-.085,-.028,.028,.085)):roche(c+g['up']*t+g['d']*.115+g['n']*.045,(.038,.065,.050),'wrist.'+e,'pierre2',g['d'],16,be=.006)
    h,n,o=J['upperleg01.'+e],J['lowerleg01.'+e],J['foot.'+e];seg(h,n,((.20,(.135,.15,.145)),(.68,(.115,.13,.125))),'upperleg01.'+e);roche(n+A([0,0,.06]),(.095,.095,.075),'lowerleg01.'+e,'marbre');seg(n,o,((.34,(.12,.13,.125)),(.80,(.135,.12,.135))),'lowerleg01.'+e,('pierre2','pierre'));roche(A([o[0]+s*.01,.065,o[2]+.06]),(.125,.070,.19),'foot.'+e)
M_=dict(pierre=dict(c='#6d6a63',r=.95,k='tissu'),pierre2=dict(c='#575650',r=.95,k='tissu'),marbre=dict(c='#a29c8d',r=.9,k='tissu'),lueur=dict(c='#3a0402',r=.1,e=[1,.02,.01],ao=0))
if __name__=='__main__':b.export('out/golem.glb',M_)
