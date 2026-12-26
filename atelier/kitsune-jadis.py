# Red Kitsune autrefois : la même femme, sans rien de moderne. Pour les cinématiques seulement ; le visage reste sous un masque de renard en bois laqué.
import re
s=open('kitsune.py').read()
def r(a,b,n=1):
    global s;assert s.count(a)>=1,a[:70];s=s.replace(a,b)
def coupe(a,b,mis=''):
    """Remplace tout ce qui va de la ligne `a` à la ligne `b` (exclue)."""
    global s;i=s.index(a);j=s.index(b,i);s=s[:i]+mis+s[j:]
r("b=femme()","b=femme(0.)")
r("c96(b,'L')\n","")
coupe("# sacoches à chargeurs modernes","M_=dict(")
r("canon=bouche(b)","canon=bouche(b)")
i=s.index("p,n=at(80);ax=nz(A([-.05");s=s[:i]+'''def ranger_(dy):
    """La poignée du sabre, une seconde fois, au fourreau : visible quand la main est vide."""
    o_=bm(A([[0,0,0],[1,0,0],[0,1,0],[0,0,1]]));B_=o_[1:]-o_[0]
    for V,F,mt,bn,c_,cr in list(b.parts):
        if bn==wr and mt not in('lame','fente'):v=(V-o_[0])@np.linalg.inv(B_)-A([0,dy,0]);b.add(place(v,y0,y=ax,x=n),F,mt,'rangee',1,cr)
ranger_(.098);Y_=y0
'''+s[i:]
r("[('dosA','root',A(DOS['waki']['main']))]","[('dosA','root',A(DOS['waki']['main'])),('rangee','root',Y_)]")
coupe("    V,F=b.shell(h,k,(s*.62,0,.8)","    # jambière : longue")
# --- pieds : tabi blancs et sandales de paille, au lieu des bottes à talon
coupe("    # escarpin-botte\n","# ---- masque de renard à filtres","""    fm=b.W[:,b.idx['foot.'+e]]>.4;fv=b.V[fm];z0,z1=fv[:,2].min(),fv[:,2].max();cx=(fv[:,0].min()+fv[:,0].max())/2
    V,F=b.region((l['foot']+l['lowerleg01']>.5)&(b.V[:,1]<a[1]+.10)&(b.V[:,0]*s>0),.0065,[sub(1)]);V[:,1]=np.maximum(V[:,1],.020);b.add(V,F,'blanc_s')
    T_=[(0,-.012),(.026,-.008),(.034,.02),(.034,.09),(.042,(z1-z0)*.66),(.043,(z1-z0)*.84),(.030,(z1-z0)*.98),(.008,z1-z0+.014)]
    hx=a[0]*.85+cx*.15;mi=lambda z:hx+(cx-hx)*ss(.05,.15,z);pts=crv([(mi(z)+x,0,z0+z) for x,z in T_]+[(mi(z)-x,0,z0+z) for x,z in T_[::-1]],48)
    for y0_,y1_,k_,m_ in((.0,.011,1.05,'paille'),(.011,.021,1.,'paille')):
        c0=pts.mean(0);v,f=slab([(p[0],-p[2]) for p in c0+(pts-c0)*k_],y1_-y0_,[bev(.0025,2)]);b.add(np.stack([v[:,0],v[:,2]+(y0_+y1_)/2,-v[:,1]],1),f,m_,'foot.'+e)
    for i in range(9):
        z=z0+.02+(z1-z0-.03)*i/8;w=np.interp(z,pts[:24,2],np.abs(pts[:24,0]-cx))+.002;v,f=sweep([(cx-w,.0215,z),(cx,.0225,z),(cx+w,.0215,z)],.0026,n=5);b.add(v,f,'paille','foot.'+e,.8,70)
    bt=BVHTree.FromPolygons([tuple(q) for q in V],[tuple(q) for q in F]);w_=lambda P,W,ix,e=e,a=a:(W.__setitem__((slice(None),ix['foot.'+e]),1-ss(a[1]-.004,a[1]+.05,P[:,1])),W.__setitem__((slice(None),ix['lowerleg01.'+e]),ss(a[1]-.004,a[1]+.05,P[:,1])))
    def surf(x,y,z,d):q=bt.ray_cast(Vector((x,y,z)),Vector(d));return A(q[0])+A(q[1])*.003 if q[0] else None
    top=[surf(cx+dx,.3,z1-.030-.0,(0,-1,0)) for dx in(0,)]
    for sd in(1,-1): # lanières : de l'orteil au cou-de-pied, puis autour de la cheville
        q=[p for p in[surf(cx-s*.012,.3,z1-.040,(0,-1,0)),surf(cx+sd*.012,.3,z1-.075,(0,-1,0)),surf(cx+sd*.024,.3,z1-.105,(0,-1,0)),surf(cx+sd*.2,.040,z1-.135,(-sd,0,0))] if p is not None]
        v,f=sweep(crv(q,12),.0050,.0034,7);b.add(v,f,'cordon_r','foot.'+e,1,70)
        q=[p for p in[surf(cx+sd*.2,.040,z1-.135,(-sd,0,0)),surf(a[0]+sd*.2,.060,a[2]+.020,(-sd,0,0)),surf(a[0]+sd*.2,.085,a[2]-.004,(-sd,0,0)),surf(a[0],.100,a[2]-.3,(0,0,1))] if p is not None];v,f=sweep(crv(q,12),.0050,.0034,7);b.add(v,f,'cordon_r',w_,1,70)
    for y in(.092,.106):
        q=[surf(a[0]+math.sin(t)*.2,y+.006*math.cos(t),a[2]+math.cos(t)*.2,(-math.sin(t),0,-math.cos(t))) for t in np.linspace(0,2*math.pi,25)];q=[p for p in q if p is not None];v,f=sweep(q+[q[0]],.0048,.0036,7);b.add(v,f,'cordon_r',w_,1,70)
# hakama court, bouffant, serré sous le genou ; manches de kimono serrées au coude
hy,ky,ay=J['upperleg01.L'][1],J['lowerleg01.L'][1],J['foot.L'][1]
V,F=b.region((b.V[:,1]<hy+.09)&(b.V[:,1]>ky-.105)&(l['wrist']+l['finger']+l['lowerarm01']<.1),lambda V:.0085+.040*ss(ky-.10,ky+.06,V[:,1])*(1-.93*ss(hy-.22,hy-.05,V[:,1]))*np.clip(.55+.45*np.sign(V[:,0])*V[:,0]/.12,.35,1),[sub(1)],lambda V:.0055*np.sin(np.arctan2(V[:,2],np.abs(V[:,0])-.09)*11+V[:,1]*6)+.003*np.sin(np.arctan2(V[:,2],np.abs(V[:,0])-.09)*23)+plis(b,1.2)(V));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'rouge_s','auto',1,70)
def ab_(V):
    t=np.zeros(len(V))
    for e in'LR':u,w=J['upperarm01.'+e],J['lowerarm01.'+e];q=((V-u)@(w-u))/((w-u)@(w-u));t=np.where(V[:,0]*(1 if e=='L' else -1)>.09,q,t)
    return t
tb_=ab_(b.V);V,F=b.region((l['upperarm01']+l['lowerarm01']+l['clavicle']>.45)&(np.abs(b.V[:,0])>.105)&(tb_<1.12)&(tb_>-.10)&(l['wrist']<.1),lambda V:.006+.030*np.sin(np.clip(ab_(V)/1.12,0,1)*math.pi)**.8*ss(.02,.35,ab_(V)),[sub(1)],plis(b,1.6));V,F=bl(V,F,[dec(.6)]);b.add(V,F,'blanc_s','auto',1,70)
""")
# --- masque : bois laqué blanc, oreilles, moustaches peintes, cordons ; plus aucun filtre
i=s.index("    # filtres de joue\n");j=s.index("v,f=ball(.0078,14,9,(1.15,.8,.9))",i)
s=s[:i]+"""    for y0_,y1_,w,x1 in((-.020,-.014,.0020,.062),(-.031,-.030,.0020,.054),(-.041,-.046,.0018,.044)):paint([(.030,y0_-.003),((.030+x1)/2,(y0_+y1_)/2),(x1,y1_)],w)
    q=crv([on(s*x,y,.0008) for x,y in((.003,-.0665),(.012,-.0655),(.022,-.0600),(.031,-.0510))],14);head(sweep(q,.0020*np.sin(np.linspace(.2,3.0,14))+.0002,.0009,6,up=(0,0,1)),'rouge_peint',1,80)
    p=A(on(s*.070,.020,.002));v,f=lathe([(.0075,0),(.0080,.002),(.0045,.0045)],14);head((place(v,p,y=nz(A([s*.8,0,.5]))),f),'or')
    head(sweep(crv([p,p+A([s*.012,-.040,-.006]),p+A([s*.010,-.085,.002]),p+A([s*.014,-.125,.006])],14),.0026,n=6),'cordon_r',1,70);c=p+A([s*.014,-.125,.006]);v,f=lathe([(.0045,.004),(.0075,0),(.0068,-.006),(.0095,-.030),(.0105,-.048),(.0085,-.050)][::-1],12);head((A(v)+c,f),'cordon_r',1,60)
    head(sweep(crv([p,A([s*.092,.012,.010]),A([s*.092,.014,-.050])],10),.0034,.0018,6),'cordon_r',1,70)
"""+s[j:]
r("(.0165,-.0010),(.030,.0045),(.046,.0145),(.060,.0255),(.0715,.0360)","(.0165,-.0010),(.030,.0035),(.046,.0115),(.060,.0205),(.0715,.0300)")
# --- la seconde épaulière, à droite
i=s.index("# ---- épaulière unique (sode), à gauche");j=s.index("# ---- brassards (kote), gants");bloc=s[i:j]
d=bloc.replace("'upperarm01.L'","'upperarm01.R'").replace("'lowerarm01.L'","'lowerarm01.R'").replace("A([1,.75,0])","A([-1,.75,0])");s=s[:j]+d+s[j:]
i=s.index("# ruban rouge au bras droit");j=s.index("# ---- jambes :",i);s=s[:i]+s[j:]
r("M_=dict(laque_n","M_=dict(paille=dict(c='#c8a262',r=.95,k='tissu'),laque_n")
r("out/kitsune.glb","out/kitsune-jadis.glb")
exec(compile(s,'kitsune-jadis','exec'))
