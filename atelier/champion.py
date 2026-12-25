# Le Champion : roi déchu en harnois gothique d'acier poli, grande cape noire doublée de pourpre, heaume fermé à étrave, épée à deux mains.
from kit import *
from corps import *
M='macrodetails/'
def heros():
    t={M+'caucasian-male-young':1,M+'universal-male-young-maxmuscle-averageweight':.85,M+'universal-male-young-averagemuscle-averageweight':.15,M+'height/male-young-maxmuscle-averageweight-maxheight':.7,M+'proportions/male-young-maxmuscle-averageweight-idealproportions':1.}
    def mod(V,J): # proportions héroïques : épaules larges, taille haute, jambes longues, petite tête
        hip=J(V,'upperleg01.L')[1];y=V[:,1].copy();V[:,1]=np.where(y<hip,hip+(y-hip)*1.15,y);sh=J(V,'upperarm01.L');xs=abs(sh[0]);yn=J(V,'neck01')[1];wa=hip+(yn-hip)*.38
        k=np.where(np.abs(V[:,0])>xs*.92,1.,ss(wa,sh[1]-.02,V[:,1]));V[:,0]+=np.sign(V[:,0])*np.minimum(np.abs(V[:,0]),xs)*.17*k;w=np.exp(-((V[:,1]-wa)/.10)**2)*(np.abs(V[:,0])<.26);V[:,0]*=1-.05*w
        c=J(V,'neck01');h=ss(yn+.015,yn+.07,V[:,1])[:,None]*(np.abs(V[:,0])<.14)[:,None];return V*1.06
    return Body(t,mod)
b=heros();J=b.J;hc=b.hc;l=b.lk;K=1.04;fw=(0,0,1);both=((1,'L'),(-1,'R'));R1=np.random.RandomState(8)
yn=J['neck01'][1];yb=J['root'][1]+.055;yS=J['spine01'][1];ya=J['foot.L'][1];xs_=J['upperarm01.L'][0]
H=lambda P:np.asarray(P)*K+hc+A([0,.004,-.004])
def head(VF,mat,c=1.,cr=38):b.add(H(VF[0]),VF[1],mat,'head',c,cr)
W2=lambda i,j,f:(lambda P,W,ix:(W.__setitem__((slice(None),ix[i]),f(P)),W.__setitem__((slice(None),ix[j]),1-f(P))))
def nappe(f,us,vs,mat,bone,ep=.0045,cr=30,c=1.,ferme=False,b_=.0014):
    """Surface paramétrée f(u,v) épaissie : la base de toutes les plaques."""
    V=A([f(u,v) for u in us for v in vs]);m=len(vs);F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(us)-1) for j in range(m-1)]
    if ferme:V,F=weld(V,F)
    V,F=bl(V,F,[sol(ep)]+([bev(b_,1)] if b_ else []));b.add(V,F,mat,bone,c,cr)
def filet(P,r,mat,bone,ry=None,n=6,up=(0,1,0),c=1.):V,F=sweep(P,r,ry,n,up=up);b.add(V,F,mat,bone,c,70)
# ---- dessous : gambison noir, mailles
V,F=b.region((l['head']<.5)&(l['finger']<.3)&(l['wrist']<.6)&(l['foot']<.5),.009,[],plis(b,.7));V,F=bl(V,F,[dec(.45)]);b.add(V,F,'maille')
V,F=b.region((l['finger']+l['wrist'])>.35,.0032,[sub(1)]);V,F=bl(V,F,[dec(.55)]);b.add(V,F,'cuir')
# ---- le coffre
T_=b.V[(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01'))>.75)&(b.V[:,1]>yb-.02)&(b.V[:,1]<yn-.10)];RX=np.percentile(np.abs(T_[:,0]),98);ZC=(T_[:,2].max()+T_[:,2].min())/2;RZ=(T_[:,2].max()-T_[:,2].min())/2;yH=yn-.050;yW=yb+.115
def tr(a,y,e=0.):
    t=math.radians(a);s_,c=math.sin(t),math.cos(t);v=(y-yb)/(yH-yb);w=.69+.38*float(ss(.10,.70,v))-.12*float(ss(.82,1.,v));rx=(RX+.022)*w;av=c>0;rz=(RZ+.020)*(.86+(.26 if av else .12)*float(ss(.12,.56,v))-.24*float(ss(.72,1.,v)))
    r=(abs(s_/rx)**2.3+abs(c/rz)**2.3)**(-1/2.3)
    if av:r+=.036*math.exp(-(abs(t)/.20)**1.35)*float(ss(.05,.35,v))*(1-float(ss(.80,1.,v)))
    return A([s_*(r+e),y,ZC+c*(r+e)])
def cannel(a,n,amp):return amp*(abs(math.sin(math.radians(a)*n))**.55-.6)
bordh=lambda a:yH-.030+.034*float(ss(4,40,abs(a)))-.135*float(ss(46,82,abs(a)))
def poitrail(a,v): # haut du plastron, cannelé en éventail
    y0=yW+.02;y=y0+(bordh(a)-y0)*v;return tr(a,y,.008+cannel(a*(1-.25*v),9,.0042)*float(ss(.02,.25,v))*(1-float(ss(.72,.92,v)))*(abs(a)>9)*(abs(a)<76))
us=np.linspace(-94,94,150);nappe(poitrail,us,np.linspace(0,1,20),'acier',W2('spine01','spine03',lambda P:ss(yb+.18,yS+.05,P[:,1])),cr=24)
pl_=lambda a:.150*max(0,1-(abs(a)/56))**1.15+.012 # la pansière monte en pointe sur la poitrine
def pansiere(a,v):y0=yW-.006+.018*math.exp(-(a/30)**2);y1=yW+.055+pl_(a);return tr(a,y0+(y1-y0)*v,.0145+cannel(a*(1+.35*v),8,.0034)*float(ss(.05,.3,v))*(1-float(ss(.80,1.,v)))*(abs(a)>7)*(abs(a)<70))
nappe(pansiere,us,np.linspace(0,1,14),'acier',W2('spine01','spine03',lambda P:ss(yb+.22,yS+.06,P[:,1])),cr=24)
def nerv(f,a,v0,v1,r_,bone,conv=.25,mat='acier'):
    P=[f(a*(1-conv*(1-v)),v) for v in np.linspace(v0,v1,14)];filet(P,r_*np.sin(np.linspace(.35,math.pi-.12,14))**.6,mat,bone,n=5,up=(1,0,0) if abs(a)>45 else (0,0,1))
for a in(16,30,44,58,-16,-30,-44,-58):nerv(poitrail,a,.12 if abs(a)>35 else .34,.90,.0052,W2('spine01','spine03',lambda P:ss(yb+.18,yS+.05,P[:,1])),.45)
for a in(13,26,39,52,-13,-26,-39,-52):nerv(pansiere,a,.12,.93,.0044,W2('spine01','spine03',lambda P:ss(yb+.22,yS+.06,P[:,1])),-.35)
nerv(poitrail,0,.05,.97,.0062,W2('spine01','spine03',lambda P:ss(yb+.18,yS+.05,P[:,1])),0)
filet([pansiere(a,1.)+A([0,0,0]) for a in np.linspace(-93,93,90)],.0036,'or','spine03');filet([poitrail(a,.985) for a in np.linspace(-93,93,90)],.0062,'or','spine01');filet([pansiere(a,.03) for a in np.linspace(-93,93,80)],.0036,'or','spine03')
dos=lambda a,v:tr(a+180,yW+(yH+.010-.13*float(ss(46,84,abs(a)))-yW)*v,.004+cannel(a*(1-.3*v),8,.0036)*float(ss(.05,.3,v))*(1-float(ss(.75,.95,v)))*(abs(a)>8))
nappe(dos,np.linspace(-94,94,110),np.linspace(0,1,18),'acier',W2('spine01','spine03',lambda P:ss(yb+.18,yS+.05,P[:,1])),cr=24)
# ---- braconnière à lames pointues, tassettes en écailles longues
for i in range(4):
    e=.010+.0085*i;y1=yW+.004-.034*i;f=lambda a,v,i=i,e=e,y1=y1:tr(a,y1-(.046+.026*max(0,1-abs(a)/34)+.010*max(0,1-abs(abs(a)-180)/30))*v,e+.003*v);us_=np.linspace(-180,180,100);nappe(f,us_,(0,.5,1),'acier','spine05' if i<2 else 'root',.004,30,1,True);filet([f(a,.97)+A([0,0,0]) for a in us_],.0024,'or','spine05' if i<2 else 'root')
def ceint(a,e=.044):p=tr(a,yb+.004,e);return p,nz(p-A([0,p[1],ZC]))
for ac,lg,s,e in((38,42,1,'L'),(-38,42,-1,'R'),(86,40,1,'L'),(-86,40,-1,'R')):
    wt=(lambda P,W,ix,e=e:(lambda q:(W.__setitem__((slice(None),ix['root']),1-q),W.__setitem__((slice(None),ix['upperleg01.'+e]),q)))(.72*(1-ss(yb-.22,yb-.03,P[:,1]))))
    N=6 if abs(ac)<60 else 5
    for i in range(N):
        def f(u,v,i=i,ac=ac,lg=lg,N=N):
            a=ac+u*lg/2*(1-.055*i-(.35*v if i==N-1 else 0)*0);p,n=ceint(a,.030);bas=(.050+(.060*(1-abs(u)**1.4) if i==N-1 else .014*(1-u*u)))*v;q=p+n*(.004+.017*i+.012*v-.016*u*u+cannel(u*90,4.5,.0030)*(abs(u)<.85));q[1]=yb-.040-.044*i-bas;return q
        nappe(f,np.linspace(-1,1,29),(0,.4,.8,1.),'acier',wt,.004,28);filet([f(u,.985) for u in np.linspace(-1,1,25)],.0024,'or',wt)
# ---- jupe de mailles, pans de drap noir déchirés, doublés de pourpre
wj=jupe(b,yb,.92,.62,.06,cz=ZC);bc=lambda a:ceint(a,.022);drape(b,bc,yb-.03,0,360,lambda u:.27,lambda q,a:.012+.045*q,lambda i,q:.007*q*math.sin(i*2*math.pi*22),'maille',wj,96,6,t=.002)
def pan(a0,a1,L0,ph,ev0,mat,dz=0.,n=34,m=22,bone=None):
    G=[]
    for i in range(n+1):
        u=i/n;a=a0+(a1-a0)*u;p,d=bc(a);lo=L0*(1-.10*abs(noise(A([[u*3.1+ph,1.7,0]]),1.)[0])-.13*max(0,noise(A([[u*11+ph,4.2,0]]),1.)[0])-.05*max(0,noise(A([[u*31+ph,8.2,0]]),1.)[0]))
        for j in range(m+1):q=j/m;G.append(p+d*(ev0+.13*q**1.2+q**.7*(.024*math.sin(u*9+ph)+.010*math.sin(u*23+ph*2+q*3))+dz)+A([0,yb-.012-p[1]-q*lo,0]))
    F=[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)];V,F=bl(G,F,[sol(.003,0)]);b.add(V,F,mat,bone or wj,1,75)
for a0,a1,L0,ph in((-19,19,.80,1.),(118,242,.74,2.),(52,112,.60,4.),(-112,-52,.60,6.)):pan(a0,a1,L0,ph,.030,'drap');pan(a0,a1,L0*.985,ph,.030,'pourpre',-.0085)
# ---- ceinturon et chaîne
q=[ceint(a,.060) for a in np.linspace(0,360,61)];V,F=strap([x[0]+A([0,-.028-.012*math.cos(math.radians(a-60)),0]) for x,a in zip(q,np.linspace(0,360,61))],.026,.007,A([x[1] for x in q]));b.add(V,F,'cuir_n','root')
for a in range(0,360,15):p,n=ceint(a,.064);v,f=slab([(-.009,-.012),(.009,-.012),(.012,0),(.009,.012),(-.009,.012),(-.012,0)],.005,[bev(.001,1)]);b.add(place(v,p+A([0,-.028-.012*math.cos(math.radians(a-60)),0]),y=(0,1,0),z=n),f,'or','root',1,40)
# ---- plaques de membres : révolution autour d'un axe, bord en pointe, cannelures
def rayon(a,bb,ref,off,n=48,m=20,t0=0.,t1=1.,lis=2.2):
    ax=nz(bb-a);L=np.linalg.norm(bb-a);r=A(ref,float);r=nz(r-ax*(r@ax));q=np.cross(ax,r);R=np.zeros((n,m))
    for i in range(n):
        for j in range(m):g=2*math.pi*i/n;w=t0+(t1-t0)*j/(m-1);h=b.bvh.ray_cast(Vector(a+ax*L*w),Vector(r*math.cos(g)+q*math.sin(g)),.30);R[i,j]=h[3] if h[0] else np.nan
    R[np.isnan(R)]=np.nanmedian(R);R=gaussian_filter(R,(lis,lis*.7),mode=('wrap','nearest'))+off
    def f(deg,w,e=0.):
        x=(deg/360*n)%n;i=int(x);u=x-i;y=np.clip((w-t0)/(t1-t0),0,1)*(m-1);j=min(m-2,int(y));v=y-j;rr=(R[i%n,j]*(1-u)+R[(i+1)%n,j]*u)*(1-v)+(R[i%n,j+1]*(1-u)+R[(i+1)%n,j+1]*u)*v+e;g=math.radians(deg);return a+ax*L*w+(r*math.cos(g)+q*math.sin(g))*rr
    f.ax=ax;f.r=r;f.q=q;return f
def aile(o,z,y,R,mat,bone,n=7,ouv=150,ep=.006):
    """Éventail cannelé, en coquille : coudes et genoux."""
    G=[];us=np.linspace(-1,1,43);z=nz(z);y=nz(A(y)-z*(A(y)@z));x=np.cross(y,z)
    for u in us:
        t=math.radians(u*ouv/2);k=abs(math.cos(u*n*math.pi/2))**.6
        for v in np.linspace(.12,1,8):r=R*v*(1.-.10*(1-k)*v);G.append(o+(x*math.cos(t)+y*math.sin(t))*r+z*(.004+.020*v*v*(.4+.6*k)+.010*math.sin(v*3)))
    F=[(i*8+j,(i+1)*8+j,(i+1)*8+j+1,i*8+j+1) for i in range(42) for j in range(7)];V,F=bl(G,F,[sol(ep*.7),bev(.001,1)]);b.add(V,F,mat,bone,1,26);V,F=sweep([G[i*8+7] for i in range(43)],.0022,n=5);b.add(V,F,'or',bone,1,70)
# ---- jambes
for s,e in both:
    h,k,a=J['upperleg01.'+e],J['lowerleg01.'+e],J['foot.'+e];u_,d_='upperleg01.'+e,'lowerleg01.'+e
    f=rayon(h,k,fw,.021,t0=.12,t1=.98);top=lambda d:.34-.085*max(0,1-abs(d)/60)
    nappe(lambda d,v:f(d,top(d)+(.88-top(d))*v,.009*math.exp(-(d/9)**2)+cannel(d,6,.0030)*(abs(d)>14)*float(ss(.08,.3,v))*(1-float(ss(.8,.98,v)))),np.linspace(-125,125,90),np.linspace(0,1,12),'acier',u_,.0045,26);filet([f(d,top(d)+.004,.005) for d in np.linspace(-125,125,60)],.0034,'or',u_)
    g=rayon(k,a,fw,.019,t0=.02,t1=.99)
    nappe(lambda d,v:g(d,.13+.80*v+.045*max(0,1-abs(d)/40)*(v>.9),.013*math.exp(-(d/8)**2)*math.sin(min(1,v*1.3)*math.pi*.8)+.007*math.sin(v*math.pi)),np.linspace(-180,180,80),np.linspace(0,1,16),'acier',d_,.0045,26,1,True);filet([g(d,.93+.045*max(0,1-abs(d)/40),.004) for d in np.linspace(-180,180,60)],.0030,'or',d_)
    # genouillère : coque en étrave, deux lames, éventail
    kn=k+A([0,.004,0]);V,F=sdf(lambda P,c=kn,s=s:np.maximum(smin(S.ell(P-c,(s*.002,0,.030),(.062,.082,.056)),S.cap(P-c,(0,-.060,.066),(0,.066,.070),.014,.010),.030),(c[2]-.002)-P[...,2]),kn-A([.09,.11,.03]),kn+A([.09,.11,.13]),.0065,.5);b.add(V,F,'acier',W2(u_,d_,lambda P,kk=k:ss(kk[1]-.05,kk[1]+.05,P[:,1])),1,28)
    for dy,bn in((.066,u_),(.092,u_),(-.066,d_),(-.092,d_)):
        q=f if dy>0 else g;w=(1-abs(dy)/np.linalg.norm(k-h)) if dy>0 else abs(dy)/np.linalg.norm(a-k);nappe(lambda d,v,q=q,w=w,dy=dy:q(d,w+(v-.5)*.075+.03*max(0,1-abs(d)/40)*(1 if dy<0 else -1),.013-.004*(abs(dy)>.08)),np.linspace(-100,100,34),(0,.5,1),'acier',bn,.004,28)
    aile(k+A([s*.052,.0,.012]),(s,0,.30),(0,1,0),.078,'acier',d_,7,200)
    # soleret effilé
    fm=(b.W[:,b.idx['foot.'+e]]>.4);fv=b.V[fm];cx=(fv[:,0].min()+fv[:,0].max())/2;z0,z1=fv[:,2].min()-.006,fv[:,2].max()+.020;L=z1-z0
    def sol_(u,v): # u : angle, v : talon -> pointe
        w=.052*(1-.0*v)*(math.sin(min(1,v*2.2+.35)*math.pi*.5))*(1-float(ss(.62,1.03,v))**1.4*.93);hh=.118*(1-float(ss(.20,.62,v))*.50)*(1-float(ss(.70,1.03,v))*.80);t=u*math.pi/2;ar=.0035*(abs(math.sin(v*math.pi*8))**.6 if v>.30 else 1);return A([cx+s*.004*v+math.sin(t)*(w+ar),max(.004,.010+hh*math.cos(t)**.8+ar) if abs(u)<.999 else .004,z0+L*1.10*v])
    nappe(sol_,np.linspace(-1,1,21),np.linspace(0,1,46),'acier','foot.'+e,.004,26);v_,f_=slab([(cx-.050,z0),(cx+.050,z0),(cx+.055,z0+L*.55),(cx+.030,z0+L*.9),(cx,z0+L*1.08),(cx-.030,z0+L*.9),(cx-.055,z0+L*.55)],.012);v_=A(v_)[:,[0,2,1]]+A([0,.007,0]);b.add(v_,[q[::-1] for q in f_],'cuir_n','foot.'+e)
# ---- bras
for s,e in both:
    a0,a1,w1=J['upperarm01.'+e],J['lowerarm01.'+e],J['wrist.'+e];u_,d_='upperarm01.'+e,'lowerarm01.'+e;ob=nz(-b.hand[e]['n']);o=nz(A([s,.8,0]))
    f=rayon(a0,a1,o,.015,t0=.25,t1=.98);nappe(lambda d,v:f(d,.42+.44*v,.004*math.sin(v*math.pi)),np.linspace(-180,180,50),np.linspace(0,1,7),'acier',u_,.004,28,1,True)
    g=rayon(a1,w1,ob,.015,t0=.05,t1=1.);nappe(lambda d,v:g(d,.18+.60*v,.007*math.exp(-(d/10)**2)+.006*math.sin(v*math.pi*.9)+cannel(d,5,.0026)*(abs(d)>15)*math.sin(v*math.pi)),np.linspace(-180,180,64),np.linspace(0,1,10),'acier',d_,.004,26,1,True)
    f1=nz(w1-a1);bk=nz(a1-(a0+w1)/2);V,F=sdf(lambda P:smin(S.ell(P-a1,tuple(bk*.016),(.050,.056,.050)),S.cap(P-a1,tuple(bk*.045),tuple(bk*.082),.018,.004),.022),a1-.12,a1+.12,.0070,.5);b.add(V,F,'acier',W2(u_,d_,lambda P:.5+0*P[:,0]),1,28)
    sd=nz(np.cross(f1,bk));sd=sd if sd@A([0,0,1])>0 else -sd;aile(a1+sd*.034+bk*.006,sd,f1,.080,'acier',d_,7,210)
    # gantelet à longue manchette évasée et pointue
    nappe(lambda d,v:g(d,.98-(.40+.10*max(0,1-abs(d)/50))*v,.012+.030*v**1.6+cannel(d,5,.0024)*v),np.linspace(-180,180,64),np.linspace(0,1,8),'acier',d_,.004,26,1,True);filet([g(d,.98-(.40+.10*max(0,1-abs(d)/50)),.043) for d in np.linspace(-180,180,64)],.0028,'or',d_,up=f1)
    h_=b.hand[e]
    for i in range(3):v,f_=box(.082-.004*i,.034,.009,.003,.96,2);b.add(place(v,w1*(1-(.20+.27*i))+h_['c']*(.20+.27*i)-h_['n']*(.030-.001*i),z=-h_['n'],y=h_['d']),f_,'acier','wrist.'+e)
    for i in range(2,6):
        for j in(1,2,3):
            p0=J[f'finger{i}-{j}.{e}'];p1=J[f'finger{i}-{j+1}.{e}'] if j<3 else p0+(p0-J[f'finger{i}-2.{e}'])*.8;v,f_=box(.021,np.linalg.norm(p1-p0)*.86,.009,.003,.84);b.add(place(v,p0*.5+p1*.5-h_['n']*.0125,z=-h_['n'],y=p1-p0),f_,'acier',f'finger{i}-{j}.{e}')
        p0=J[f'finger{i}-1.{e}'];v,f_=lathe([(.0095,-.004),(.0085,.004),(.0045,.012),(.0008,.020)],8);b.add(place(v,p0-h_['n']*.015,y=nz(-h_['n']-h_['d']*.25)),f_,'acier','wrist.'+e,1,40)
    # ---- épaules : grandes coquilles gothiques. À gauche, la plus haute se dresse en garde-cou
    d=nz(a1-a0);oo=nz(A([s,1.05,0])-d*(A([s,1.05,0])@d));qv=np.cross(d,oo);c0=a0+A([-s*.012,.022,-.004]);G_=1.26 if s>0 else 1.16
    def coq(i,G_=G_,c0=c0,d=d,oo=oo,qv=qv,s=s):
        def f(u,v): # u : -1 (dos) .. 1 (devant), v : 0 en haut .. 1 bord en pointe
            t=u*math.radians(112-7*i);pt=.030*max(0,1-abs(u)*1.7);x=-.092+.052*i+(.078+pt*1.3)*v if i else -.135+(.150+pt*1.5)*v;r=(.098-.0052*i)*G_*(1-.30*float(ss(.0,-.14,x)))+.010*math.sin(v*math.pi*.8)+.010*v+cannel(u*90,6.5,.0042)*float(ss(.1,.4,v))*(1-float(ss(.86,1.,v)))*(i==0 or i>3);return c0+d*x*1.06+oo*math.cos(t)*r*1.04+qv*math.sin(t)*r*.98
        return f
    for i in range(6,-1,-1):f=coq(i);nappe(f,np.linspace(-1,1,60 if i==0 else 40),np.linspace(0,1,9 if i==0 else 5),'acier',u_,.0048,26);filet([f(u,.985) for u in np.linspace(-1,1,50)],.0028,'or',u_,up=d)
    for u in(.22,.44,.66,-.22,-.44,-.66):
        f=coq(0);filet([f(u*(.45+.55*v),v) for v in np.linspace(.10,.92,12)],.0050*np.sin(np.linspace(.4,math.pi-.2,12))**.6,'acier',u_,n=5,up=qv)
    f=coq(0);filet([f(0,v)+oo*.002 for v in np.linspace(.0,.96,12)],np.linspace(.004,.010,12),'acier',u_,np.linspace(.003,.007,12),up=qv)
    # rondelle qui couvre l'aisselle, gravée d'un oeil clos
    c=c0+A([-s*.030,-.052,.112]);nr=nz(A([s*.22,.06,1]));v,f_=lathe([(.050,-.004),(.054,.0),(.050,.006),(.030,.010),(.012,.020),(.0015,.024)],26);b.add(place(v,c,y=nr),f_,'acier','clavicle.'+e,1,26);v,f_=torus(.0525,.0026,28,5);b.add(place(v,c+nr*.002,y=nr),f_,'or','clavicle.'+e,1,70)
def garde(u,v):t=math.radians(12+128*(u+1)/2);r=.176+.036*v**1.5+.004*math.sin(u*9);h=.165*(math.cos(u*1.40)**.6)*(1+.25*max(0,1-abs(u+.1)*2.2))*(1+.0*v);return A([math.sin(t)*r*1.06,yn-.020+h*v,ZC*.4+.002+math.cos(t)*r*.86])
nappe(garde,np.linspace(-1,1,36),np.linspace(0,1,8),'acier','clavicle.L',.0048,26);filet([garde(u,1.) for u in np.linspace(-1,1,40)],.0036,'or','clavicle.L')
# ---- gorgerin
for i in range(4):
    r0,r1,y0,y1=.150-.020*i,.128-.018*i,yn-.062+.026*i,yn-.024+.026*i;nappe(lambda a,v,r0=r0,r1=r1,y0=y0,y1=y1,i=i:A([math.sin(math.radians(a))*(r0+(r1-r0)*v)*1.02,y0+(y1-y0)*v-.022*max(0,1-abs(a)/40)*(1-v),ZC*.35+.010+.004*i+math.cos(math.radians(a))*(r0+(r1-r0)*v)*.92]),np.linspace(-180,180,60),(0,.5,1),'acier','neck01' if i>1 else 'spine01',.004,30,1,True)
# ---- heaume : grand casque fermé à étrave, plaques franches, fente en V sous une visière qui surplombe, croix de laiton rivée
zc_=-.012;rad=math.radians
def prof(T,y):return float(np.interp(y,T[0],T[1]))
AY=([-.170,-.150,-.105,-.05,.0,.035,.070,.105,.135,.158,.174],[.080,.072,.080,.0905,.0965,.099,.098,.090,.073,.049,.004])   # demi-largeur
FY=([-.170,-.150,-.105,-.05,-.01,.035,.070,.105,.135,.158,.174],[.106,.116,.150,.176,.164,.141,.132,.116,.090,.054,.004])   # étrave
BY=([-.170,-.150,-.105,-.05,.0,.035,.070,.105,.135,.158,.174],[.100,.092,.098,.108,.117,.122,.123,.115,.094,.062,.004])    # nuque
KY=([-.170,-.105,-.03,.035,.10,.174],[.16,.32,.38,.27,.14,0])                                                              # tranchant de l'étrave
def cas(d,y,e=0.):
    a=rad(d);sa,ca=math.sin(a),math.cos(a);w=prof(AY,y);f=prof(FY,y)if ca>0 else prof(BY,y);pl=prof(KY,y)*abs(math.sin(2*a))if ca>0 else .05*abs(math.sin(2*a));r=1-pl*.62
    z=zc_-.034*max(0,y-.05)/.12;y=y-.030*max(0,ca)**5*float(1-ss(-.17,-.11,y));return A([sa*(w+e)*(1-pl*.10),y,z+ca*(f+e)*r])
def cn(d,y):h=.004;return nz(np.cross(cas(d+2,y)-cas(d-2,y),cas(d,y+h)-cas(d,y-h))*-1.)
fente=lambda d:-.0010+.036*min(1,abs(d)/64.)**.95      # axe de la fente : un V tendu, qui remonte aux tempes
ouv=lambda d:.0072*float(1-ss(50,63,abs(d)))*(1-.30*float(1-ss(0,9,abs(d))))
TH=np.unique(np.r_[np.linspace(-180,-60,31),np.linspace(-60,60,61),np.linspace(60,180,31)])
def plaque(f,us,vs,mat='acier',ep=.0045,cr=26,c=1.,ferme=False,b_=.0012):
    V=A([f(u,v) for u in us for v in vs]);m=len(vs);F=[(i*m+q,(i+1)*m+q,(i+1)*m+q+1,i*m+q+1) for i in range(len(us)-1) for q in range(m-1)]
    if ferme:V,F=weld(V,F)
    V,F=bl(V,F,[sol(ep)]+([bev(b_,1)] if b_ else []));head((V,F),mat,c,cr)
# le bas : mentonnière à étrave ; son bord haut est le dessous de la fente
plaque(lambda d,v:cas(d,-.150+(fente(d)-ouv(d)+.150)*v),TH,np.linspace(0,1,15),ferme=True)
# le timbre : il coiffe la mentonnière, en surplomb au-dessus de la fente
plaque(lambda d,v:cas(d,(fente(d)+ouv(d))+(.1735-fente(d)-ouv(d))*v**.92,.0050+(.0125-.0035*abs(d)/60)*float(1-ss(0,.16,v))*float(1-ss(52,84,abs(d)))),TH,np.linspace(0,1,19),ferme=True)
# base évasée et colletin
plaque(lambda d,v:cas(d,-.146-.024*v,.003+.013*v*v),TH[::2],np.linspace(0,1,5),ferme=True)
# couvre-nuque articulé : quatre lames qui filent vers l'arrière
for k in range(4):plaque(lambda u,v,k=k:cas(180+u*(78-5*k),-.030-.030*k-.036*v,.007+.0055*k+.010*v+.020*v*k/3.*math.cos(rad(u*70))),np.linspace(-1,1,25),np.linspace(0,1,4),c=.92)
# dedans : la nuit, et la braise au fond de la fente
head(sdf(lambda P:S.ell(P,(0,.0,-.008),(.084,.120,.108)),(-.11,-.14,-.13),(.11,.14,.12),.012,.6),'noir')
for s in(1,-1):
    q=[cas(s*d,fente(d)-.0005,-.0075) for d in np.linspace(7,47,14)];head(sweep(q,.0038*np.sin(np.linspace(.35,2.75,14)),.0030,6,up=(0,1,0)),'lueur',1,80)
# arête du timbre : une lame basse, du front à la nuque
q=[cas(0,y,.004) for y in np.linspace(.060,.172,14)]+[cas(180,y,.004) for y in np.linspace(.168,-.020,18)];n_=[A([0,.35,1])]*3+[None]*(len(q)-6)+[A([0,.2,-1])]*3
t=np.linspace(0,1,len(q));V=[];F=[]
for i,p in enumerate(q):
    o=nz(p-A([0,.015,-.030]));hh=.0165*math.sin(min(1,t[i]*3.2)*math.pi/2)*(1-float(ss(.72,1,t[i])))+.0015;ta=nz(q[min(i+1,len(q)-1)]-q[max(i-1,0)]);V+=[p-o*.004+A([.0062,0,0]),p+o*hh*.55+A([.0036,0,0]),p+o*hh,p+o*hh*.55-A([.0036,0,0]),p-o*.004-A([.0062,0,0])]
for i in range(len(q)-1):
    for j in range(4):F.append((i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j))
head((A(V),F),'acier',1,20)
# la croix : bande d'étrave et bandes sous la fente, laiton rivé
def bande(P,N,w,mat='or',t=.0036):V,F=strap(P,w,t,A(N));head((V,F),mat,1,34)
ys=np.linspace(-.146,fente(0)-ouv(0)-.002,20)
for s in(1,-1):bande([cas(s*2.6,y,.0066) for y in ys],[cn(s*4,y) for y in ys],.0125)
head(sweep([cas(0,y,.0085) for y in ys],.0030,.0042,6,up=(1,0,0)),'or',1,50)
for s in(1,-1):
    D_=np.linspace(3,74,26);bande([cas(s*d,fente(d)-ouv(d)-.0066,.0062) for d in D_],[cn(s*d,fente(d)) for d in D_],.0088)
    for d in(12,26,40,54,68):v,f_=ball(.0027,6,5);head((v+cas(s*d,fente(d)-ouv(d)-.0066,.0086),f_),'or',1,80)
    for y in(-.128,-.098,-.068,-.038):v,f_=ball(.0026,6,5);head((v+cas(s*5.0,y,.0088),f_),'or',1,80)
    # pivot de la visière : rosace à huit pans
    p=cas(s*88,.026,.010);nr=nz(A([s,.04,.06]));v,f_=lathe([(.026,-.007),(.026,.0),(.021,.0045),(.013,.0055),(.010,.010),(.0015,.012)],8);head((place(v,p,y=nr),f_),'or',1,18)
    # évents : cinq fentes obliques, de plus en plus courtes
    for k in range(5):
        d0=16+9.*k;y0=-.034-.0010*k;y1=-.112+.0100*k;q=[cas(s*(d0-5.5*v),y0+(y1-y0)*v,.0030) for v in np.linspace(0,1,9)];q=[p_+cn(s*d0,(y0+y1)/2)*.0030 for p_ in q];head(sweep(q,.0056*np.sin(np.linspace(.4,2.74,9))**.5,.0030,5,up=(1,0,0)),'noir',1,80);head(sweep([p_+A([s*.0068,0,-.0026]) for p_ in q],.0022,n=4,up=(1,0,0)),'acier',1,80)
# bourrelet de surplomb, ourlet de laiton au bord de la visière et à la base
D_=np.linspace(-82,82,61);head(sweep([cas(d,fente(d)+ouv(d)+.0006,.0225-.0035*min(1,abs(d)/60)-.0115*float(ss(52,84,abs(d)))) for d in D_],.0026,n=6),'or',1,60)
head(sweep([cas(d,-.169,.0165) for d in np.linspace(-180,180,73)],.0040,n=6),'or',1,60)
# cercle royal : bas, serré, sept pointes courtes posées à plat sur l'acier
cy=lambda d:.063+.012*math.cos(rad(d));D_=np.linspace(-180,180,73);bande([cas(d,cy(d),.0092) for d in D_],[cn(d,cy(d))*A([1,.4,1]) for d in D_],.0135,t=.0042)
for d,h_,w in((0,.108,.0185),(24,.066,.0135),(-24,.066,.0135),(48,.056,.0125),(-48,.056,.0125),(74,.044,.0110),(-74,.044,.0110),(104,.034,.0100),(-104,.034,.0100)):
    t=np.linspace(0,1,9);q=[cas(d,cy(d),.0125)+A([0,h_*u,0])-nz(A([math.sin(rad(d)),0,math.cos(rad(d))]))*h_*(.10*u+.42*u*u) for u in t];head(sweep(q,w*(1-t**1.25)*(.75+.45*np.sin(np.minimum(1,t*2.2)*math.pi))+.0004,.0028*(1-t)+.0006,4,up=cn(d,cy(d))),'or',1,20)
v,f_=lathe([(.0085,-.003),(.0085,.002),(.004,.0055),(.0004,.0065)],8);head((place(v,cas(0,cy(0),.0125),y=(0,.1,1)),f_),'rune',1,20)
# crinière noire et pourpre, qui jaillit derrière la couronne
ct=H([0,.120,-.095]);ex=os_armes(b,.033,.03)+robe_os(yb,.62,ZC-RZ)+[('crin1','head',ct),('crin2','crin1',ct+A([0,-.14,-.13]))]
for i in range(120):
    a=R1.uniform(0,6.28);sp=R1.uniform(0,1)**.6;Lc=R1.uniform(.50,.80);k0=R1.uniform(0,1);q=[]
    for v in np.linspace(0,1,14):
        u_=min(1,v*3.4);q.append(A([math.cos(a)*(.003+.046*sp*math.sin(min(1,v*1.5)*1.6))+.022*math.sin(v*5+a)*v,.170-.050*(1-k0)**3-.014*k0*k0+(.050+.070*(1-(2*k0-1)**2)**.5-.02*k0)*math.sin(u_*1.9)-Lc*max(0,v-.12)**1.35,.022-.112*k0-.175*math.sin(min(1,v*1.5)*1.57)*(1-.35*k0)-.055*v+math.sin(a)*(.003+.026*sp*math.sin(v*2.2))]))
    t=np.linspace(0,1,14);w=R1.uniform(.0062,.0110)*(1-t**2.6)*np.minimum(1,t*6+.4)+.0004;V,F=sweep(H(q),w,w*.5,4,up=(0,1,.2));b.add(V,F,'crin_p' if i%5<3 else 'crin',lambda P,W,ix:(W.__setitem__((slice(None),ix['crin1']),ss(ct[1]-.26,ct[1]-.06,P[:,1])+1e-3),W.__setitem__((slice(None),ix['crin2']),1-ss(ct[1]-.26,ct[1]-.06,P[:,1]))),.7+.35*R1.rand(),80)
# ---- la cape : lourde, à grands plis, jusqu'au sol, bord en lambeaux ; noire dehors, pourpre dedans
nx,ny=96,44;yT=yn+.030;yF=.035;ZB=ZC-RZ-.05;yc=(yn-.01,yS-.20,yb-.42)
def cp(u,t,e=0.):
    tr_=.30*max(0,noise(A([[u*4.2,3.3,0]]),1.)[0])*.55+.055*noise(A([[u*13,1.3,0]]),1.)[0]+.030*noise(A([[u*37,6.3,0]]),1.)[0];bas=yF+max(0,tr_)*.55+.10*abs(u)**2.4
    a=math.radians(180-u*(82+20*t**.6));dx,dz=math.sin(a),math.cos(a);h=float(ss(0,.16,t));top=A([dx*(.150+.085*abs(u)**1.3),yT-.050*abs(u)**2.2+.024*math.cos(u*3.1),ZC*.4-.015+dz*(.140+.02*abs(u))]);rx=RX*1.15+.085+.27*t**1.1;rz=RZ+.115+.36*t**1.15;low=A([dx*rx,yT-.05-t*(yT-bas-.05),ZC+dz*rz])
    pli=t**.45*((.078*abs(math.sin(u*9.4+.35*math.sin(t*2.4)))**.7-.046)*(.30+.70*float(ss(.10,.34,abs(u))))+.018*math.sin(u*27+t*3))*(1-.25*abs(u)**4);q=top*(1-h)+low*h+A([dx,0,dz])*(pli+e+.016*math.sin(min(1,t*7)*math.pi)*(1+.5*math.sin(u*17)));q[1]=min(q[1],yT+.02-t*(yT-bas)*.99);return q
def wc(P,W,ix):
    y=P[:,1];a=ss(yc[1]-.16,yc[1]+.16,y);c=1-ss(yc[2]-.22,yc[2]+.22,y);m=np.clip(1-a-c,0,1);g=ss(.05,.34,np.abs(P[:,0]))*(y<yc[0]+.02);sx=P[:,0]>0
    for i,w in((1,a),(2,m),(3,c)):W[:,ix[f'cape{i}']]=w*(1-g)+(1e-3 if i==1 else 0);W[:,ix[f'capg{i}']]=w*g*sx;W[:,ix[f'capd{i}']]=w*g*(~sx)
us=np.linspace(-1,1,nx+1);vs=np.linspace(0,1,ny+1)
for e,mt in((0.,'cape'),(-.0095,'pourpre')):
    V=A([cp(u,t,e) for u in us for t in vs]);F=[(i*(ny+1)+q,(i+1)*(ny+1)+q,(i+1)*(ny+1)+q+1,i*(ny+1)+q+1) for i in range(nx) for q in range(ny)];b.add(V,F,mt,wc,A([.50+.62*float(ss(.10,.85,abs(math.sin(u*9.4+.35*math.sin(t*2.4)))))*(1-.0*t) if abs(u)>.16 else .95 for u in us for t in vs]) if mt=='cape' else 1.,75)
for u in(-1,1):Q=[cp(u,t,-.004) for t in np.linspace(0,.96,30)];V,F=strap(Q,.020,.012,nz(A(Q)-A([0,0,ZC])*1.-np.outer(A(Q)[:,1],[0,1,0])));b.add(V,F,'galon',wc,1,70)
def mant(u,v): # u : tour, v : du cou vers le bas
    a=u*math.pi;c=math.cos(a);av=max(0,c);w=v**.8;rx=.128+(.150-.02*av)*w;rz=.118+(.075-.050*av)*w;y=yn+.022-.030*av-(.085+.055*av+.02*(1-abs(c)))*v-.030*v*v;f=.0075*math.sin(a*13+v*4)*v+.006*math.sin(a*29)*v;return A([math.sin(a)*(rx+f),y+.004*math.sin(a*7),ZC*.4-.004+c*(rz+f)])
nappe(lambda u,v:mant(u,v),np.linspace(-1,1,110),np.linspace(0,1,9),'cape','spine01',.006,70,1,True,0);
# broderie de la cape : une couronne de lames au-dessus d'une épée, au fil d'or terni
def bro(P2,w):
    P2=crv([A([x,y,0]) for x,y in P2],max(2,len(P2)*5)) if len(P2)>2 else [A([P2[0][0]*(1-t)+P2[1][0]*t,P2[0][1]*(1-t)+P2[1][1]*t,0]) for t in np.linspace(0,1,12)]
    V,F=strap([cp(p[0],p[1],.007) for p in P2],w,.004,A([nz(cp(p[0],p[1],.05)-cp(p[0],p[1],0)) for p in P2]));b.add(V,F,'galon',wc,1,70)
bro([(0,.31),(0,.76)],.040);bro([(-.13,.36),(0,.345),(.13,.36)],.026);bro([(0,.235),(0,.30)],.018)
for k in range(-4,5):x=k*.055;bro([(x*.9,.205+.008*abs(k)*.4),(x*1.25,.205-.090*(1-abs(k)*.13))],.019)
bro([(-.22,.222),(0,.205),(.22,.222)],.017)
R2=np.random.RandomState(5)
for k in range(620):
    u=R2.uniform(-1,1);a=math.pi+u*2.45;v=R2.uniform(0,1)**.75;c=math.cos(a);sa=math.sin(a);l_=abs(sa)**1.5;rr=.138+(.085+.125*l_)*v;y=yn+.060-.050*max(0,c)-(.030+.075*v)*v-.020*l_*v;p=A([sa*rr*1.05,y,ZC*.4-.006+c*(.125+.085*v)]);o=nz(A([sa,.55-.75*v,c]));L_=R2.uniform(.070,.125)*(1-.25*(1-v));d_=nz(o+A([0,-.35,0])+R2.normal(0,.20,3));Q=[p+o*(-.012)+d_*L_*t+A([0,-.045*t*t,0]) for t in np.linspace(0,1,6)];t=np.linspace(0,1,6);w=R2.uniform(.012,.020)*(1-t**1.6)+.0006
    V,F=sweep(Q,w,w*.42,4,up=o);b.add(V,F,'fourrure',lambda P,W,ix,sa=sa:(W.__setitem__((slice(None),ix['spine01']),1-.45*min(1,abs(sa))),W.__setitem__((slice(None),ix['clavicle.L' if sa>0 else 'clavicle.R']),.45*min(1,abs(sa)))),.55+.75*R2.rand()*(.4+.6*v),80)
# col drapé, deux agrafes et leur chaîne
for k,(rr,dy) in enumerate(((.030,.0),(.026,.030),(.021,-.030))):
    Q=[A([math.sin(a)*(.150+.012*k),yn+.004+dy-.040*max(0,math.cos(a))-.020*abs(math.sin(a)),ZC*.4-.012+math.cos(a)*(.128+.008*k)]) for a in np.linspace(.95,2*math.pi-.95,46)];w=rr*np.sin(np.linspace(.3,math.pi-.3,46))**.5;V,F=sweep(Q,w,w*.8,9,up=(0,1,0));n_=normals(V,F);V=V+n_*(.007*noise(V,16)+.005*np.sin(V[:,0]*70+k))[:,None];b.add(V,F,'cape','spine01',1,60)
for s,e in both:c=A([s*.150,yn-.085,ZC+RZ*.80]);nr=nz(A([s*.35,.25,1]));v,f_=lathe([(.031,-.004),(.034,.0),(.030,.007),(.018,.010),(.010,.019),(.0015,.023)],8);b.add(place(v,c,y=nr),f_,'or','clavicle.'+e,1,20);V,F=strap(crv([cp(s*.97,.05),A([s*.185,yn-.020,ZC+RZ*.30]),c],10),.030,.008,A([nz(A([s*.6,.6,.5]))]*10));b.add(V,F,'galon','clavicle.'+e)
for r_ in(0,1):
    q=[A([.146*math.sin(t),yn-.092-.020*r_-(.030+.030*r_)*math.cos(t*1.2),ZC+RZ*.84+.100*math.cos(t)]) for t in np.linspace(-1.35,1.35,34)]
    for k,p in enumerate(q):v,f_=torus(.0070,.0019,8,4);b.add(place(v,p,y=(0,1,0) if k%2 else (0,0,1),z=(1,0,0)),f_,'or','spine01',1,80)
ex+=[('cape1','spine01',A([0,yc[0],ZB+.03])),('cape2','cape1',A([0,yc[1],ZB-.02])),('cape3','cape2',A([0,yc[2],ZB-.14]))]
for n_,s in(('capg',1),('capd',-1)):ex+=[(n_+'1','spine01',A([s*.20,yc[0],ZB+.10])),(n_+'2',n_+'1',A([s*.29,yc[1],ZB+.05])),(n_+'3',n_+'2',A([s*.38,yc[2],ZB-.03]))]
# ---- l'épée : large, deux gorges, runes rouges, quillons tombants
bm=lambda V:main_(b,'R',A(V),.033);wr='armeR';Lm=1.42;V=[];F=[];N=40
for i in range(N):
    t=i/(N-1);y=.150+t*Lm;w=(.0400-.0125*t+.006*math.exp(-(t/.03)**2))*(1-float(ss(.88,1.,t))**1.2*.988);ep=.0075*(1-.45*t)*(1-.85*float(ss(.93,1.,t)));g_=.45*(1-float(ss(.56,.66,t)));V+=[(0,y,w),(ep*.50,y,w*.70),(ep,y,w*.44),(ep*(1-g_),y,w*.24),(ep*(1-.15*g_),y,0),(ep*(1-g_),y,-w*.24),(ep,y,-w*.44),(ep*.50,y,-w*.70),(0,y,-w),(-ep*.50,y,-w*.70),(-ep,y,-w*.44),(-ep*(1-g_),y,-w*.24),(-ep*(1-.15*g_),y,0),(-ep*(1-g_),y,w*.24),(-ep,y,w*.44),(-ep*.50,y,w*.70)]
for i in range(N-1):
    for j in range(16):F.append((i*16+j,i*16+(j+1)%16,(i+1)*16+(j+1)%16,(i+1)*16+j))
F+=[tuple(range(15,-1,-1)),tuple((N-1)*16+i for i in range(16))];b.add(bm(V),F,'lame',wr,1,14)
rn=[[(-1,-1),(-1,1)],[(-1,1),(1,0)],[(1,-1),(1,1)],[(-1,0),(1,1)],[(-1,-1),(1,-.2)],[(0,-1),(0,1)],[(-1,.2),(1,.2)]]
for i in range(13):
    for sg in R1.choice(len(rn),3,replace=False):
        (z0,y0),(z1,y1)=rn[sg];yy=.24+.052*i
        for s in(1,-1):V,F=sweep([(s*.0068,yy+y0*.015,z0*.0065),(s*.0068,yy+y1*.015,z1*.0065)],.0016,.0014,4,up=(1,0,0));b.add(bm(V),F,'rune',wr,1,60)
for s in(1,-1):
    V,F=sweep(crv([(0,.118,s*.010),(0,.122,s*.075),(0,.142,s*.150),(0,.120,s*.205)],16),np.linspace(.0135,.0080,16),np.linspace(.0110,.0075,16),6,up=(1,0,0));b.add(bm(V),F,'or',wr,1,34);v,f_=slab([(-.016,-.018),(.016,-.018),(.022,.006),(0,.034),(-.022,.006)],.014,[bev(.003,1)]);b.add(bm(v[:,[2,1,0]]*A([1,-1,1])+A([0,.108,s*.212])),f_,'or',wr,1,30)
    V,F=sweep([(0,.290,s*.030),(0,.298,s*.060),(0,.330,s*.080)],[.0075,.006,.0012],.0045,6,up=(1,0,0));b.add(bm(V),F,'lame',wr,1,30)
v,f_=slab([(-.024,-.030),(.024,-.030),(.034,.006),(.016,.050),(0,.120),(-.016,.050),(-.034,.006)],.030,[bev(.004,1)]);b.add(bm(v[:,[2,1,0]]+A([0,.112,0])),[q[::-1] for q in f_],'or',wr,1,30);v,f_=lathe([(.013,-.004),(.013,.004),(.006,.008),(.001,.009)],8);b.add(bm(place(v,A([.016,.118,0]),y=(1,0,0))),f_,'rune',wr,1,30)
V,F=sweep([(0,.085-t*.40,0) for t in np.linspace(0,1,26)],.0150+.0028*np.abs(np.sin(np.linspace(0,math.pi*11,26))),.0175+.0028*np.abs(np.sin(np.linspace(0,math.pi*11,26))),10,up=(0,0,1));b.add(bm(V),F,'cuir_n',wr,1,60)
for y in(.070,-.110,-.300):v,f_=torus(.0195,.0040,16,5);b.add(bm(v*A([.9,1,1.08])+A([0,y,0])),f_,'or',wr,1,70)
v,f_=lathe([(.010,-.046),(.026,-.030),(.040,-.008),(.040,.008),(.026,.030),(.010,.046),(.002,.052)],8);b.add(bm(v*A([.72,1,1])+A([0,-.355,0])),f_,'or',wr,1,20)
M_=dict(acier=dict(c='#434954',r=.22,m=.96,k='poli',gros=3e-4,aok=.9),lame=dict(c='#a9b0ba',r=.12,m=.97,k='poli',ao=0),**{'or':dict(c='#80642f',r=.34,m=.92,k='poli',aok=.6)},maille=dict(c='#1b1d21',r=.6,m=.8,k='maille'),cuir=dict(c='#141112',r=.6,k='cuir'),cuir_n=dict(c='#1d1415',r=.6,k='cuir'),drap=dict(c='#141418',r=.9,k='tissu',ds=True),pourpre=dict(c='#6d0d16',r=.85,k='tissu',ds=True,aok=.5),cape=dict(c='#1f2028',r=.9,k='tissu',ds=True,aok=.7),galon=dict(c='#5f4a26',r=.6,k='soie',ds=True),fourrure=dict(c='#2b2a30',r=.95,k='soie',aok=.35),noir=dict(c='#040405',r=.95),lueur=dict(c='#3a0402',r=.08,e=[1,.10,.03],ao=0),rune=dict(c='#3a0402',r=.08,e=[1,.05,.02],ao=0),crin=dict(c='#0f0f13',r=.6,k='soie',aok=.4),crin_p=dict(c='#7a0f18',r=.6,k='soie',aok=.4))
if __name__=='__main__':b.export('out/champion.glb',M_,ex,meta=dict(pts=dict(lame=['armeR',bm([[0,.20,0]])[0].tolist(),bm([[0,.150+Lm,0]])[0].tolist()])))
