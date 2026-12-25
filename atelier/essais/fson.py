# bande-son du film : les bruits du jeu à l'instant exact où il les a demandés, sur le thème Lycoris au complet
import json,re,random,subprocess,numpy as np,soundfile as sf
random.seed(4);SR=48000;J='jeu/sons/'
def lire(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;return np.frombuffer(r,'f4').reshape(-1,2)
src=open('jeu/src/sons.js').read();R={k:[float(x) for x in v.split(',')] for k,v in re.findall(r"(\w+):\[([\d., ]+)\]",src[src.index('const R={'):src.index('// ---- voix')])}
NIV={k:float(v) for k,v in re.findall(r"(\w+):([\d.]+)",re.search(r"const NIV=\{([^}]*)\}",src)[1])}
B,V,C=lire(J+'banque.ogg'),lire(J+'voix.ogg'),lire(J+'recit.ogg');ib,iv,ic=[json.load(open(J+n)) for n in('banque.json','voix.json','recit.json')]
# montage : la fontaine cachait le combattant entre les images 317 et 381
A,B_,F=317,382,510;D1=(A+F-B_)/30;L=[]
for t,*r in json.load(open('/tmp/film_1.json')):
    if t<A/30:L.append([t,*r])
    elif B_/30<=t<F/30:L.append([t-(B_-A)/30,*r])
L+=[[t+D1,*r] for t,*r in json.load(open('/tmp/film_2.json'))]
import sys;D=float(sys.argv[1]);S=np.zeros((int((D+4)*SR),2),'f4');M=np.zeros_like(S);der={};vu={};fin=0;pr=0
def pose(P,src,a,d,t,v,h=1,pan=0):
    x=src[int(a*SR):int((a+d)*SR)]
    if h!=1:i=np.arange(int(len(x)/h)-1)*h;j=i.astype(int);x=x[j]*(1-(i-j))[:,None]+x[np.minimum(j+1,len(x)-1)]*(i-j)[:,None]
    i=int(t*SR);n=min(len(x),len(P)-i)
    if n>0:x=x[:n].copy();f=min(240,n);x[-f:]*=np.linspace(1,0,f)[:,None];P[i:i+n]+=x*v
for e in sorted(L,key=lambda e:e[0]):
    t,n,v,h=e[:4]
    if t<0 or t>D:continue
    if n.startswith('voix:'):
        p,c,cd=e[4:7];k=n[5:];f=iv.get('brother:'+k) or iv.get('brother:'+{'parade':'effort','peur':'halete','fierte':'rage'}.get(k,'x'))
        if not f or random.random()>c or t-der.get(n,-9)<cd or (t<fin and p<=pr):continue
        a=random.choice(f);der[n]=t;fin=t+a[1];pr=p;pose(S,V,a[0],a[1],t,NIV.get(k,.8)*v*.8);continue
    if n.startswith('recit:'):
        a=random.choice(ic[n[6:]]);pose(S,C,a[0],a[1],t,v*.5,h);continue
    if t-der.get(n,-1)<.028:continue
    der[n]=t;f=ib.get(n+':brother') or ib.get(n);r=R.get(n,[.8,0,.05])
    if not f:continue
    i=random.randrange(len(f));i=(i+1)%len(f) if len(f)>1 and i==vu.get(n) else i;vu[n]=i;pose(S,B,f[i][0]+r[1],f[i][1]-r[1],t,r[0]*v,h*(1+random.uniform(-1,1)*r[2]))
m=sum(lire(f'jeu/musiques/lycoris-{k}.ogg')*g for k,g in(('fond',1.05),('course',1.),('combat',1.)));d0=int(26.6667*SR);x=np.concatenate([m,m])[d0:d0+len(M)];M[:len(x)]=x
# les impacts creusent la musique
env=np.abs(S).max(1);n=int(.05*SR);env=np.convolve(env,np.ones(n)/n,'same');g=1-.35*np.clip(env*3.2,0,1);Y=S*.95+M*.78*g[:,None];N=int(D*SR);Y=Y[:N];q=int(1.1*SR);Y[-q:]*=np.linspace(1,0,q)[:,None]**1.3;f=int(.03*SR);Y[:f]*=np.linspace(0,1,f)[:,None]
from scipy.ndimage import minimum_filter1d,uniform_filter1d
pk=np.abs(Y).max(1);l=np.minimum(1,.92/np.maximum(pk,1e-6));l=uniform_filter1d(minimum_filter1d(l,481),481);Y*=l[:,None];sf.write('/tmp/film_son.wav',Y,SR);print('niveau',round(20*np.log10(np.sqrt((Y**2).mean())),1),'pic',round(float(np.abs(Y).max()),2),'réduction',round(float(l.min()),2),len(L),'sons')
