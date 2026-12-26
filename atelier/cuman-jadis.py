# Rogue Cuman autrefois : le cavalier des steppes, sans rien de moderne. Pour les cinématiques seulement ; le visage reste sous le masque de fer.
s=open('cuman.py').read()
def r(a,b):
    global s;assert s.count(a)>=1,a[:70];s=s.replace(a,b)
def coupe(a,b,mis=''):
    global s;i=s.index(a);j=s.index(b,i);s=s[:i]+mis+s[j:]
r("c96(b,'L')\n","")
# --- hanche droite : le carquois de cuir et ses flèches ; hanche gauche, en plus du sabre : l'arc dans son étui
coupe("p,n=c2(-96);up=nz(","p,n=c1(30);M=lambda P:place(rot(","""def etui(o,d,n,L,w0,w1,ep,mat):
    q=[o+d*L*t for t in np.linspace(0,1,9)];x=nz(np.cross(d,n));V,F=sweep(q,np.interp(np.linspace(0,1,9),[0,.06,.5,1],[w0*.94,w0,(w0+w1)/2,w1]),np.full(9,ep),14,up=n);b.add(V,F,mat,'root',1,50);return x
p,n=c2(-98);dq=nz(A([.02,-1.,-.34]));o=p+n*.060+A([0,.020,.055]);x=etui(o,dq,n,.46,.060,.040,.036,'cuir_r');x=nz(np.cross(dq,n))
for t in(.03,.30,.62,.95):w=float(np.interp(t,[0,.5,1],[.060,.050,.040]));v,f=lathe([(.0375,-.007),(.0395,-.004),(.0395,.004),(.0375,.007)],22,w/.036*1.02,1.03);b.add(place(v,o+dq*.46*t,y=dq,z=n),f,'bronze','root')
for i in range(5):v,f=slab([(0,.022),(.013,0),(0,-.022),(-.013,0)],.004,[bev(.001,1)]);b.add(place(v,o+dq*(.105+.066*i)+n*.0375,z=n,y=dq),f,'bronze' if i%2 else 'laniere','root')
for i in range(13):
    u=(i%5-2)/2.4;k_=(i//5-1)*.6;c=o+x*u*.042+n*k_*.026+dq*.04;dd=nz(-dq+x*(u*.10+R1.normal()*.03)+n*(k_*.08+R1.normal()*.03));L=.150+.045*R1.rand();v,f=sweep([c,c+dd*L],.0032,n=6);b.add(v,f,'bois_f','root',1,60)
    for a in range(3):
        t_=a*2.094+i;e1=nz(np.cross(dd,A([.2,.1,1])));e2=np.cross(dd,e1);z_=e1*math.cos(t_)+e2*math.sin(t_);P=[c+dd*(L-.072),c+dd*(L-.060)+z_*.013,c+dd*(L-.010)+z_*.015,c+dd*(L-.002)];v,f=bl(A(P),[(0,1,2,3)],[sol(.0012,0)]);b.add(v,f,('plume','plume_r','plume')[a],'root',1,40)
    v,f=ball(.0042,7,5);b.add(v+c+dd*L,f,'laniere','root')
V,F=strap(crv([o+dq*.04-x*.045,o+dq*.02-x*.050+A([0,.075,.0]),c1(-80)[0]+c1(-80)[1]*.01],8),.020,.0045,A([n]*8));b.add(V,F,'cuir_c','root')
# l'arc composite, débandé dans son étui, dans le dos à gauche
p,n=c2(140);dq=nz(A([.10,-1.,-.16]));o=p+n*.055+A([0,.045,0]);etui(o,dq,n,.42,.068,.036,.022,'cuir_c');x=nz(np.cross(dq,n))
for t in(.04,.42,.94):w=float(np.interp(t,[0,.5,1],[.068,.052,.036]));v,f=lathe([(.0232,-.006),(.0250,-.003),(.0250,.003),(.0232,.006)],22,w/.022*1.02,1.05);b.add(place(v,o+dq*.42*t,y=dq,z=n),f,'bronze','root')
q=crv([o+dq*.06-x*.02,o-dq*.08-x*.030,o-dq*.20-x*.004,o-dq*.30+x*.045,o-dq*.345+x*.085,o-dq*.340+x*.118],26);V,F=sweep(q,np.interp(np.linspace(0,1,26),[0,.3,.7,.85,1],[.015,.0165,.013,.009,.006]),np.interp(np.linspace(0,1,26),[0,.5,1],[.011,.010,.007]),10,up=n);b.add(V,F,'bois_f','spine05',1,60)
for t in(.34,.52,.74,.90):i=int(t*25);d_=nz(A(q[i+1])-A(q[i-1]));v,f=lathe([(.0125,-.010),(.0135,-.007),(.0135,.007),(.0125,.010)],12,1.25,1.);b.add(place(v*A([1-.35*(t>.8)]*1+[1,1-.35*(t>.8)]),A(q[i]),y=d_,z=n),f,'laniere' if t<.8 else 'os_','spine05')
""")
i=s.index("# ---- porte-chargeurs moderne sanglé");s=s[:i]+'''def ranger_(dy):
    """La poignée du sabre, une seconde fois, au fourreau : visible quand la main est vide."""
    o_=bm(A([[0,0,0],[1,0,0],[0,1,0],[0,0,1]]));B_=o_[1:]-o_[0]
    for V,F,mt,bn,c_,cr in list(b.parts):
        if bn==wr and mt not in('lame','fente'):v=(V-o_[0])@np.linalg.inv(B_)-A([0,dy,0]);b.add(place(v,y0,y=ax,x=n),F,mt,'rangee',1,cr)
ranger_(.070);ex+=[('rangee','root',y0)]
'''+s[i:]
# --- la poitrine : un miroir de bronze, tenu par des lanières de cuir
coupe("for y,h_ in((yM-.045,.022),(yM+.030,.022)):","# ---- demi-cape","""yM=yb+.225;p0,n0=pl_(0,yM);M=lambda P:place(np.asarray(P),p0+n0*.004,y=n0,z=(0,1,0))
v,f=lathe([(.098,-.004),(.101,.001),(.096,.007),(.082,.008),(.079,.012),(.052,.019),(.049,.024),(.024,.030),(.018,.037),(.006,.041),(.0005,.042)],44);b.add(M(v),f,'argent','spine03',1,30)
v,f=torus(.0985,.0052,48,8);b.add(M(v+A([0,.003,0])),f,'bronze','spine03',1,80);v,f=torus(.0505,.0032,36,7);b.add(M(v+A([0,.0215,0])),f,'bronze','spine03',1,80)
for k in range(12): # soleil martelé
    a=k*math.pi/6;d_=A([math.sin(a),0,math.cos(a)]);v,f=sweep([d_*.055+A([0,.0185,0]),d_*.066+A([0,.0165,0]),d_*.078+A([0,.0125,0])],[.0062,.0048,.0008],.0024,6,up=(0,1,0));b.add(M(v),f,'bronze','spine03',1,60)
    v,f=ball(.0046,8,6,(1,.7,1));b.add(M(v+d_*.0895+A([0,.0085,0])),f,'bronze','spine03')
for s_ in(1,-1):
    for x0,y0_,x1,y1_,bn in((.066,.070,.128,yn-.100-yM,'spine01'),(.094,-.020,.196,-.050,'spine03')):
        q=[];N_=[]
        for k in range(12):t=k/11;p,n=pl_(s_*(x0+(x1-x0)*t),yM+y0_+(y1_-y0_)*t,.002);q.append(p);N_.append(n)
        V,F=strap(q,.030,.0055,A(N_));b.add(V,F,'cuir_r',bn,1,60);p,n=q[4],N_[4];v,f=box(.040,.022,.009,.002);d_=nz(q[5]-q[3]);b.add(place(v,p+n*.004,y=d_,z=n),f,'bronze',bn)
        for k in(7,9):v,f=lathe([(.0055,0),(.0055,.003),(.0025,.005)],8);b.add(place(v,q[k]+N_[k]*.004,y=N_[k]),f,'bronze',bn)
""")
r("M_=dict(sangle","M_=dict(bois_f=dict(c='#6b4426',r=.6,k='bois'),plume=dict(c='#e3dccb',r=.9,ds=True),plume_r=dict(c='#a5201c',r=.9,ds=True),os_=dict(c='#ddd2b8',r=.5),sangle")
r("'cuir_c','gomme',haut","'cuir_c','cuir',haut")
r("(a-hc" if False else "out/cuman.glb","out/cuman-jadis.glb")
exec(compile(s,'cuman-jadis','exec'))
