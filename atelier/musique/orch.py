# Orchestre d'échantillons : hauteur vérifiée par mesure, niveaux égalisés, nuances, boucles, spatialisation, réverbération.
import os;os.makedirs('cache',exist_ok=True)
import numpy as np,soundfile as sf,glob,re,os,pickle,hashlib
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
SR=44100;V='VSCO-2-CE/';C='VCSL/';F='msf/FluidR3_GM/';NB={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def nom(f):
    b=os.path.splitext(os.path.basename(f))[0];m=re.findall(r'(?:^|[_\-])([A-G])([#b]?)(-?\d)(?=$|[_\-])',b)
    if not m:return None
    n,a,o=m[-1];return NB[n]+(a=='#')-(a=='b')+12*(int(o)+1)
def hauteur(x):
    x=x.mean(1) if x.ndim>1 else x;n=len(x);k=x[min(int(.25*SR),n//3):][:16384]
    if len(k)<3000 or np.abs(k).max()<1e-4:return 0
    k=k-k.mean();a=np.fft.irfft(np.abs(np.fft.rfft(k*np.hanning(len(k)),65536))**2)[:SR//25];a=a/a[0];lo=SR//2200
    # premier grand pic d'autocorrélation
    i0=np.argmax(a<.3) if (a<.3).any() else lo;i0=max(lo,i0);p=a[i0:];mx=p.max();
    for i in range(1,len(p)-1):
        if p[i]>mx*.88 and p[i]>=p[i-1] and p[i]>=p[i+1]:break
    y0,y1,y2=p[i-1],p[i],p[i+1];d=(y0-y2)/(2*(y0-2*y1+y2)+1e-12);return 69+12*np.log2(SR/(i0+i+d)/440)
class Inst:
    def __init__(s,motif,gain=1.,pan=0.,larg=1.,rev=.3,att=0.,rel=.18,dec=None,vf=None,mono=False,hp=None,lp=None):
        s.gain,s.pan,s.larg,s.rev,s.att,s.rel,s.hp,s.lp=gain,pan,larg,rev,att,rel,hp,lp;s.S={};s.rr=0;fs=[f for f in sorted(glob.glob(motif)) if (vf is None or re.search(vf,f))]
        h='cache/i'+hashlib.md5((motif+str(vf)+str(len(fs))+'6').encode()).hexdigest()+'.pkl'
        if os.path.exists(h):T=pickle.load(open(h,'rb'))
        else:
            L=[]
            for f in fs:
                m=nom(f)
                if m is None:continue
                x,sr=sf.read(f,always_2d=True,dtype='f4')
                if sr!=SR:x=resample_poly(x,SR,sr).astype('f4')
                if x.shape[1]==1:x=np.repeat(x,2,1)
                a=np.abs(x).max(1)
                if a.max()<1e-3:continue
                i=int(np.argmax(a>a.max()*.02));x=x[max(0,i-60):];v=re.search(r'_v(?:l)?(\d)',f);v=int(v[1]) if v else 2 if re.search(r'_f(?:_|\.)',f) else 1;L.append([m,v,x,hauteur(x),f])
            d=[p-m for m,v,x,p,f in L if p];o=int(np.round(np.median(d)/12))*12 if d else 0;T=[]
            for m,v,x,p,f in L:
                e=p-m-o;m2=m+o+(e if abs(e)<.6 else 0);w=x[:int(1.2*SR)];q=int(.08*SR);r=.72*max(np.sqrt((w[i:i+q]**2).mean()) for i in range(0,max(1,len(w)-q),q//2))+1e-5;T.append((m2,v,x,r))
            print(f'{motif[-46:]:46s} {len(T):3d} sons, octave {o:+d}, étendue {min(t[0] for t in T):.0f}-{max(t[0] for t in T):.0f}, justesse médiane {np.median([abs(p-m-o) for m,v,x,p,f in L if p and abs(p-m-o)<.6] or [9])*100:.0f}c, hors {sum(abs(p-m-o)>=.6 for m,v,x,p,f in L)}');pickle.dump(T,open(h,'wb'))
        s.T=T;s.vm=max(t[1] for t in T)
    def son(s,mi,dur,vel,rel=None,att=None,saut=0.):
        vis=1+vel*(s.vm-1);b=min(abs(t[0]-mi)+.0 for t in s.T);c=[t for t in s.T if abs(t[0]-mi)<b+.6];bv=min(abs(t[1]-vis) for t in c);c=[t for t in c if abs(t[1]-vis)<bv+.01];s.rr+=1;m,v,x,r=c[s.rr%len(c)]
        k=2**((mi-m)/12);n=int((dur+(rel or s.rel))*SR);besoin=int(n*k)+4;o=int(saut*SR)
        if len(x)-o<besoin and len(x)>1.6*SR and s.boucle:
            # prolonge un son tenu par fondus croisés dans sa partie stable
            a,b_=int(len(x)*.30),int(len(x)*.70);z=x[a:b_];f=min(len(z)//3,int(.35*SR));y=x[o:b_].copy();w=np.sqrt(np.linspace(0,1,f))[:,None]
            while len(y)<besoin:y=np.concatenate([y[:-f],y[-f:]*w[::-1]+z[:f]*w,z[f:]])
            x=y;o=0
        i=np.arange(min(n,int((len(x)-o-2)/k)))*k+o;j=i.astype(int);g=(i-j)[:,None].astype('f4');y=x[j]*(1-g)+x[j+1]*g
        y=y*(.09/r*(.22+.78*vel**1.5)*s.gain);A=att if att is not None else s.att
        if A:q=min(len(y),int(A*SR));y[:q]*=(np.linspace(0,1,q)**.8)[:,None]
        R=min(len(y),int((rel or s.rel)*SR))
        if len(y)>=n-2:y[-R:]*=(np.linspace(1,0,R)**1.5)[:,None]
        else:q=min(len(y),400);y[-q:]*=np.linspace(1,0,q)[:,None]
        return y
    boucle=True
class Coup:
    """Percussion sans hauteur : fichiers rangés du plus doux au plus fort."""
    def __init__(s,niveaux,gain=1.,pan=0.,rev=.35,ton=1.,larg=1.):
        s.N=[];s.gain,s.pan,s.rev,s.ton,s.larg=gain,pan,rev,ton,larg;s.rr=0
        for m in niveaux:
            L=[]
            for f in sorted(glob.glob(m)):
                x,sr=sf.read(f,always_2d=True,dtype='f4');x=np.repeat(x,2,1) if x.shape[1]==1 else x;a=np.abs(x).max(1);i=int(np.argmax(a>a.max()*.05));L.append(x[max(0,i-40):])
            assert L,m;s.N.append(L)
        s.ref=max(np.abs(x).max() for x in s.N[-1])
    def son(s,mi,dur,vel,**k):
        L=s.N[min(len(s.N)-1,int(vel*len(s.N)*.999))];s.rr+=1;x=L[s.rr%len(L)];t=s.ton*(2**((mi or 0)/12))
        if t!=1:i=np.arange(int((len(x)-2)/t))*t;j=i.astype(int);x=x[j]*(1-(i-j))[:,None]+x[j+1]*(i-j)[:,None]
        y=x*(s.gain*.8/np.abs(x).max()*(.15+.85*vel**1.6))
        if dur and dur*SR<len(y):n=int(dur*SR);r=int(.09*SR);y=y[:n+r].copy();y[-r:]*=np.linspace(1,0,r)[:,None][-len(y[-r:]):]
        return y
class Timbales(Inst):
    def __init__(s,gain=1.,pan=.1,rev=.45):
        s.gain,s.pan,s.larg,s.rev,s.att,s.rel=gain,pan,1.,rev,0,.3;s.T=[];s.rr=0;s.boucle=False
        for f in sorted(glob.glob(V+'Percussion/Timpani/Timpani*_Hit_*.wav')):
            x,sr=sf.read(f,always_2d=True,dtype='f4');a=np.abs(x).max(1);x=x[max(0,int(np.argmax(a>a.max()*.05))-40):];k=x.mean(1)[4000:4000+32768];S=np.abs(np.fft.rfft(k*np.hanning(len(k)),262144));fr=np.fft.rfftfreq(262144,1/sr);z=(fr>62)&(fr<220);p=fr[z][np.argmax(S[z])];s.T.append((69+12*np.log2(p/440),int(re.search(r'_v(\d)',f)[1]),x,np.sqrt((x[:SR//2]**2).mean())))
        s.vm=max(t[1] for t in s.T)
def espace(rt=2.6,pre=.02,clair=5200,n=2,graine=3):
    g=np.random.default_rng(graine);L=int(rt*1.25*SR);t=np.arange(L)/SR;y=np.zeros((L,2))
    for lo,hi,k in((40,250,1.05),(250,1200,1.),(1200,4000,.72),(4000,11000,.36)):
        w=g.normal(0,1,(L,2));w=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),w,axis=0);w*=np.exp(-6.9*t/(rt*k))[:,None]*(1 if hi<clair*1.3 else .55);y+=w
    y*=np.clip(t/.035,0,1)[:,None]**.6
    for i in range(14):d=int(g.uniform(.006,.075)*SR);y[d,i%2]+=g.uniform(-1,1)*9*np.exp(-d/SR*18)
    y=np.concatenate([np.zeros((int(pre*SR),2)),y]);return (y/np.sqrt((y**2).sum(0))).astype('f4')
def placer(y,pan,larg):
    if larg!=1:m=y.mean(1,keepdims=True);y=m+(y-m)*larg
    a=(pan+1)*np.pi/4;return y*np.array([np.cos(a),np.sin(a)],'f4')*1.414
def filt(x,t,f,o=2):return sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0).astype('f4')
class Morceau:
    def __init__(s,bpm,dur,graine=1):s.bpm=bpm;s.b=60/bpm;s.n=int(dur*SR);s.dur=dur;s.P={};s.g=np.random.default_rng(graine);s.R={}
    def piste(s,nom_):return s.P.setdefault(nom_,np.zeros((s.n+SR*8,2),'f4'))
    def j(s,nom_,inst,t,mi,d,v=.7,hum=.006,**k):
        """t et d en temps musicaux ; mi : note, liste de notes ou None."""
        for q,m in enumerate(mi if isinstance(mi,(list,tuple)) else [mi]):
            tt=max(0,t*s.b+s.g.normal(0,hum));y=placer(inst.son(m,(d or 0)*s.b,float(np.clip(v*(1+s.g.normal(0,.05)),.02,1)),**k),inst.pan,inst.larg);i=int(tt*SR);P=s.piste(nom_);e=min(len(y),len(P)-i)
            if e>0:P[i:i+e]+=y[:e]
        s.R[nom_]=inst
    def ajoute(s,nom_,y,t=0.):P=s.piste(nom_);i=int(t*SR);e=min(len(y),len(P)-i);P[i:i+e]+=y[:e]
def desiffler(y,seuil=.30):
    """Adoucit les s, ch, ts : la bande aiguë ne dépasse plus une part du niveau de la voix."""
    h=filt(y,'highpass',3800);n=int(.006*SR);env=lambda x:np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')+1e-12);e=env(y);v=e[e>e.max()*.08];s=seuil*np.percentile(v,60);g=np.minimum(1,(s/np.maximum(env(h),1e-9)))**.9;g=np.convolve(g,np.ones(n)/n,'same');z=y-h+h*g;e2=env(z);p=np.percentile(v,97)*1.25;return (z*np.minimum(1,p/np.maximum(e2,1e-9))**.8).astype('f4')
def choeur(Y,g,n=3,larg=.9,pan=0.,prof=1.):
    """Multiplie chaque chanteur : retards qui dérivent lentement, donc justesse et attaque propres à chacun."""
    N=Y.shape[1];z=np.zeros((N,2),'f4');t=np.arange(N,dtype='f8')
    for q,y in enumerate(Y):
        y=y.astype('f4')
        for k in range(n):
            m=N//4000+4;w=np.cumsum(g.normal(0,1,m));w=np.convolve(w-np.linspace(w[0],w[-1],m),np.ones(5)/5,'same');w=w/(np.abs(w).max()+1e-6);d=(g.uniform(.004,.034)+.0075*prof*np.interp(t,np.arange(m)*4000,w)+.0035*prof*(1+np.sin(2*np.pi*g.uniform(.25,.6)*t/SR+g.uniform(0,6))))*SR
            x=np.interp(t-d,t,y,left=0);p=np.clip(pan+larg*g.uniform(-1,1),-1,1);a=(p+1)*np.pi/4;z+=np.outer(x*g.uniform(.75,1.1),[np.cos(a),np.sin(a)]).astype('f4')
    return z/np.sqrt(len(Y)*n)
CIB=dict(solo=-14.5,choeur=-15.5,perc=-14.5,cymb=-22,cuivres=-17.5,ostinato=-19,cordes=-19.5,basses=-17.5,orgue=-18,piano=-18,harpe=-18,koto=-18,santur=-20,flute=-17.5,vent=-18,cloches=-23,basse=-19)
def finir(M,vol,rev,ir,sortie,cible=-13.5,duck=None):
    """Mixage : volumes, envois de réverbération, égalisation, limiteur. Renvoie des mesures."""
    N=M.n+SR*8;sec=np.zeros((N,2),'f4');env=np.zeros((N,2),'f4');D={}
    for k,x in M.P.items():
        # niveau perçu (pondéré) des passages forts, ramené à la cible en dB
        z=(filt(x,'highpass',90)+.5*filt(x,'highpass',1600))[:M.n];q=z[:len(z)//8820*8820].reshape(-1,8820,2);e=np.sqrt((q**2).mean((1,2)));e=e[e>e.max()*.03];niv=20*np.log10(np.percentile(e,85)+1e-9);cible_=vol.get(k,CIB.get(k,-20));v=10**((cible_-niv)/20)
        r=rev.get(k,M.R[k].rev if k in M.R else .3);x=x*v;D[k]=round(20*np.log10(v),1);sec+=x;env+=filt(x,'highpass',140)*r
    w=np.stack([fftconvolve(env[:,c],ir[:,c])[:N] for c in(0,1)],1);y=sec+w*.9;y=filt(y,'highpass',28);y=y+.42*filt(y,'highpass',3000,1)+.22*filt(y,'highpass',7000,1);b=filt(y,'lowpass',160,1);y=y-b+np.repeat(b.mean(1,keepdims=True),2,1)
    # compression douce puis limiteur à anticipation
    e=np.sqrt(np.maximum(1e-9,sosfilt(butter(1,6,fs=SR,output='sos'),(y**2).mean(1))));s0=np.percentile(e[:M.n],80);g=np.where(e>s0*.75,(e/(s0*.75))**-.32,1.);y*=g[:,None]
    f=int(3*SR);a=M.n;y=y[:a+f];y[-f:]*=(np.linspace(1,0,f)**1.6)[:,None]
    kk=filt(filt(y,'highpass',90),'highpass',90)+.5*filt(y,'highpass',1600);bl=np.array([np.mean(kk[i:i+int(.4*SR)]**2) for i in range(0,len(kk)-int(.4*SR),int(.1*SR))]);lo=-0.69+10*np.log10(2*bl[bl>bl.max()*.02].mean());y*=10**((cible-lo)/20)
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    y=np.tanh(y*.9)/.9 if False else y;pk=np.abs(y).max(1);g=np.minimum(1,.93/np.maximum(pk,1e-6));g=uniform_filter1d(minimum_filter1d(g,441),441);y=y*g[:,None];y=np.clip(y,-.97,.97)
    sf.write(sortie,y,SR,subtype='PCM_16');return y,D,lo
