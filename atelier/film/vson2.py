# bande-son de la vitrine : Ira coupé à la mesure, les bruits du jeu à leur instant exact
import json,re,random,subprocess,numpy as np,soundfile as sf
from scipy.ndimage import minimum_filter1d,uniform_filter1d
random.seed(7);SR=48000;J='jeu/sons/';BAR=VRAI=240/178
def lire(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,'f4').reshape(-1,2)
from plans2 import PLANS;P=[(n,0) for n in PLANS];IM={n:int(subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'/tmp/vt2/{n}.mp4'],capture_output=True,text=True).stdout.strip().strip(',')) for n,_ in P};D=sum(IM.values())/30;print(len(P),'plans',D,'s')
src=open('jeu/src/sons.js').read();R={k:[float(x) for x in v.split(',')] for k,v in re.findall(r"(\w+):\[([\d., ]+)\]",src[src.index('const R={'):src.index('// ---- voix')])}
NIV={k:float(v) for k,v in re.findall(r"(\w+):([\d.]+)",re.search(r"const NIV=\{([^}]*)\}",src)[1])}
B,V,C=lire(J+'banque.ogg'),lire(J+'voix.ogg'),lire(J+'recit.ogg');ib,iv,ic=[json.load(open(J+n)) for n in('banque.json','voix.json','recit.json')]
C2=lire(J+'campagne.ogg');ic2=json.load(open(J+'campagne.json'))
S=np.zeros((int((D+4)*SR),2),'f4');T0={}
def pose(src,a,d,t,v,h=1,borne=1e9):
    x=src[int(a*SR):int((a+d)*SR)]
    if h!=1:i=np.arange(int(len(x)/h)-1)*h;j=i.astype(int);x=x[j]*(1-(i-j))[:,None]+x[np.minimum(j+1,len(x)-1)]*(i-j)[:,None]
    i=int(t*SR);n=min(len(x),len(S)-i,int((borne-t)*SR))
    if n>0:x=x[:n].copy();f=min(3600 if n<len(x) or borne<1e9 else 240,n);x[-f:]*=np.linspace(1,0,f)[:,None];S[i:i+n]+=x*v
t0=0;nb=0
for n,b in P:
    b=IM[n]/30;L,H=json.load(open(f'/tmp/vt2/{n}.json'));T0[n]=t0;der={};vu={};fin=0;pr=0
    for e in L:
        t,s,v,h=e[:4]
        if t<0 or t>b-.02:continue
        # la queue d'un son peut déborder un peu sur le plan suivant
        if s.startswith('voix:'):
            p,c,cd=e[4:7];k=s[5:];pers=iv.get(H+':'+k);f=pers or(iv.get('brother:'+{'parade':'effort','peur':'halete','fierte':'rage'}.get(k,'x')) if H=='brother' else None)
            if not f or random.random()>c or t-der.get(s,-9)<cd or (t<fin and p<=pr):continue
            a=random.choice(f);der[s]=t;fin=t+a[1];pr=p;pose(V,a[0],a[1],t0+t,NIV.get(k,.8)*v*.8,1,t0+b+.25);nb+=1;continue
        if s.startswith('recit:'):
            k=s[6:];X,Y_=(C,ic) if k in ic else (C2,ic2)
            if k not in Y_:continue
            a=random.choice(Y_[k]);pose(X,a[0],a[1],t0+t,v*.5,h,t0+b+.5);nb+=1;continue
        if t-der.get(s,-1)<.028:continue
        der[s]=t;f=ib.get(s+':'+H) or ib.get(s);r=R.get(s,[.8,0,.05])
        if not f:continue
        i=random.randrange(len(f));i=(i+1)%len(f) if len(f)>1 and i==vu.get(s) else i;vu[s]=i;pose(B,f[i][0]+r[1],f[i][1]-r[1],t0+t,r[0]*v,h*(1+random.uniform(-1,1)*r[2]),t0+b+.6);nb+=1
    t0+=b
# musique : (premier plan, mesure du morceau où il commence)
m=lire('jeu/musiques/ira.mp3');q=np.arange(int(len(m)*BAR/VRAI)-2)*(VRAI/BAR);j=q.astype(int);w=(q-j)[:,None].astype('f4');m=m[j]*(1-w)+m[j+1]*w
M=np.zeros_like(S);SEC=[('a1',0),('b1',4),('c1',20),('e1',36),('f1',44),('g1',58),('h1',68),('h2',68)];f=int(.02*SR)
for k,(n,b) in enumerate(SEC):
    a=int(round(T0[n]*SR));z=int(round(T0[SEC[k+1][0]]*SR)) if k+1<len(SEC) else len(M);d=int(round(b*BAR*SR));g0=min(f,a);x=m[d-g0:d+z-a].copy()
    if g0:x[:g0]*=np.linspace(0,1,g0)[:,None]
    if k+1<len(SEC):x[-f:]*=np.linspace(1,0,f)[:,None]
    M[a-g0:a-g0+len(x)]+=x
env=np.abs(S).max(1);n=int(.05*SR);c=np.cumsum(np.r_[np.zeros(n),env]);env=(c[n:]-c[:-n])/n;g=1-.35*np.clip(env*3.2,0,1);N=int(D*SR);Y=(S*.8+M*.88*g[:,None])[:N]
q=int(1.0*SR);Y[-q:]*=np.linspace(1,0,q)[:,None]**1.3;f=int(.03*SR);Y[:f]*=np.linspace(0,1,f)[:,None]
pk=np.abs(Y).max(1);l=np.minimum(1,.92/np.maximum(pk,1e-6));l=uniform_filter1d(minimum_filter1d(l,481),481);Y*=l[:,None];sf.write('/tmp/vitrine.wav',Y.astype('f4'),SR)
db=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1)
print(nb,'sons · niveau',db(Y),'pic',round(float(np.abs(Y).max()),2),'réduction max',round(float(l.min()),2),'réduit >3dB',round(float((l<.7).mean()),3));print({n:(round(T0[n],2),db(Y[int(T0[n]*SR):int((T0[n]+IM[n]/30)*SR)])) for n,b in P})
