"""Monte sons/banque.ogg et sons/banque.json à partir d'enregistrements CC0 (voir sons/SOURCES.md).
Usage : python outils/montage.py DOSSIER   (DOSSIER contient les dépôts cités dans SOURCES.md, Low-Ruins compris)"""
import sys,subprocess,json,glob,os
import numpy as np
from scipy.signal import butter,sosfilt,resample_poly
SR=48000;D=sys.argv[1];ICI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sons');rg=np.random.default_rng(7)
F=D+'/FreeFirearmsSFXLibrary/';K=D+'/kenney-impact-sounds-for-godot/addons/kenney impact sounds/';C=D+'/conquest/client/sounds/'
def lire(f,mono=True):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    x=np.frombuffer(b,'f4').reshape(-1,2).astype(float);return x
def fam(p):return [lire(f) for f in sorted(glob.glob(p))]
def debut(x,s=.12):m=np.abs(x).max(1);i=int(np.argmax(m>m.max()*s));return x[max(0,i-48):]
def coups(x,s=.45,e=.8):
    m=np.abs(x).max(1);r=[];d=-9e9
    for i in np.flatnonzero(m>m.max()*s):
        if i-d>e*SR:r.append(i)
        d=i
    return r
def f(x,t,*hz):return sosfilt(butter(2,hz if len(hz)>1 else hz[0],t,fs=SR,output='sos'),x,axis=0)
def vite(x,v): # lecture plus rapide (aigu) ou plus lente (grave)
    n=int(len(x)/v);i=np.linspace(0,len(x)-1,n);return np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
def fin(x,d,o=.08):
    n=int(d*SR);y=np.zeros((n,2));m=min(n,len(x));y[:m]=x[:m];k=int(o*SR);y[-k:]*=np.linspace(1,0,k)[:,None]**2;return y
def norme(x,p=1.):return x/(np.abs(x).max()+1e-9)*p
def mel(d,*c):
    y=np.zeros((int(d*SR),2))
    for x,g,t in c:
        a=int(t*SR);m=min(len(x),len(y)-a)
        if m>0:y[a:a+m]+=x[:m]*g
    return y
def sat(x,k):return np.tanh(x*k)/np.tanh(k)
def mord(x,g=.5,m=1.6,a=1.5): # moins de grave, plus de médium et d'attaque : reste percutant sur de petites enceintes
    b=f(x,'low',150);h=f(x,'high',900);return f(b*g+(x-b-h)*m+h*(m+a),'high',38)
def grave(f0,f1,d,g=1.):
    t=np.arange(int(d*SR))/SR;h=f1+(f0-f1)*np.exp(-t/(d*.22));y=np.sin(2*np.pi*np.cumsum(h)/SR)*np.exp(-t/(d*.30))*g;y[:96]*=np.linspace(0,1,96);return np.stack([y,y],1)
def env(x,d):t=np.arange(len(x))/SR;return x*np.exp(-t/d)[:,None]
B={}
# ---- coups de feu : claquement de près + écho lointain + corps grave d'un calibre 12
P=lambda n:lire(F+'Prepared SFX/'+n+'.wav')
pres=[x[i-60:] for x in(P('1911/A_42P'),P('Walther PPQ/X_39P')) for i in coups(x)];loin=[x[i-60:] for x in(P('1911/A_34P'),) for i in coups(x,.6,2)];corps=[x[i-60:] for x in(P('Model 12/K_22P'),) for i in coups(x)]
def tir(p,l,c,v,d=1.25):
    y=mel(d,(f(norme(vite(p,v)[:SR]),'high',70),1.0,0),(f(norme(vite(c,v*.95)[:SR]),'low',420),.95,0),(f(norme(l[:2*SR]),'low',5200),.62,.012),(grave(120,42,.26),.75,.001));return fin(sat(norme(mord(y,.42,1.5,1.3),2.6),1.8),d,.45)
for n,v in(('brother',.96),('kitsune',1.10),('cuman',.88)):B['tir:'+n]=[tir(pres[i%len(pres)],loin[i%len(loin)],corps[i%len(corps)],v*(1+.02*(i-1.5))) for i in range(4)]
M=lambda i:debut(lire(F+f'Master Tracks/1911/A_{i}.wav'),.2)
B['vide']=[fin(norme(f(M(19),'high',200),.55),.22)]
B['recharge']=[fin(mel(1.35,(norme(f(M(5),'high',150)),.75,0),(norme(f(M(4),'high',120)),.95,.46),(norme(f(M(11),'high',120)),1.,.92)),1.35,.1)]
# ---- lames et élans
S=fam(C+'swing-sword-*.mp3');H=fam(C+'swing-cleaver-*.mp3');G=fam(C+'swing-hammer-*.mp3');KI=fam(C+'swing-kick-*.mp3')
B['lame:kitsune']=[fin(norme(f(vite(x,1.18),'high',260),.9),.34) for x in S];B['lame:brother']=[fin(norme(f(vite(x,1.05),'high',200),.8),.30) for x in KI];B['lame:cuman']=[fin(norme(f(vite(x,.92),'high',110),1.),.42) for x in H]
B['esquive']=[fin(norme(f(f(vite(x,.95),'high',220),'high',220),.9),.45) for x in G[:4]]
# ---- impacts sur la pierre
mine=fam(K+'impact_mining_*.ogg');poing=fam(K+'impact_punch_heavy_*.ogg');plaque=fam(K+'impact_plate_heavy_*.ogg');metal=fam(K+'impact_metal_heavy_*.ogg');choc=fam(C+'clash-*.mp3');pied=fam(C+'kick-*.mp3');broie=fam(C+'crush-*.mp3');mou=fam(K+'impact_soft_heavy_*.ogg');cloche=fam(K+'impact_bell_heavy_*.ogg');pierre=fam(C+'stone-shot-*.mp3');pasg=fam(C+'kaiju-step-*.mp3')
N=lambda L,i:norme(debut(L[i%len(L)]))
def impact(i,acier,lourd,d):
    y=mel(d,(f(vite(N(mine,i),.86 if lourd else 1.),'high',120),.95,0),(vite(N(poing,i),.80 if lourd else .95),1.0,0),(env(f(N(choc,i),'high',900),.07),acier,0),(vite(N(plaque,i),.72),.7 if lourd else .22,0),(grave(150 if lourd else 170,40 if lourd else 58,.30 if lourd else .15),1.25 if lourd else .8,0))
    if lourd:y+=mel(d,(vite(N(pied,i),.82),.9,0),(vite(N(broie,i),.75),.6,.004),(env(f(N(corps,i),'low',300),.16),.7,0))
    return fin(sat(norme(mord(y,.42 if lourd else .34,1.7,2.2),2.1),1.6),d,.12)
B['coup']=[impact(i,.55,False,.42) for i in range(6)];B['gros']=[impact(i,.25,True,.75) for i in range(5)]
B['balle']=[fin(sat(norme(mel(.36,(f(N(mine,i),'high',500),1.,0),(vite(N(pierre,i),1.2),.8,0),(grave(200,80,.08),.5,0)),1.4),1.4)*.8,.36) for i in range(4)]
# ---- pierre qui éclate
def brise(i,d,v,n,g):
    c=[(vite(N(plaque,i),.6*v),.8,0),(vite(N(mine,i),.62*v),1.,0),(grave(120*v,30,.55),1.3,0),(env(f(N(corps,i),'low',600),.3),.9,0),(vite(N(broie,i),.6*v),.7,.01)]
    for q in range(n):
        t=.05+rg.random()**1.6*(d-.35);c.append((vite(N(mine if q%3 else pierre,int(rg.integers(9))),v*rg.uniform(.7,1.5)),g*rg.uniform(.15,.55)*(1-t/d),t))
    return fin(sat(norme(mord(mel(d,*c),.30,1.8,2.6),2.1),1.5),d,.35)
B['brise']=[brise(i,1.5,1.,16,1.) for i in range(3)];B['geant']=[brise(i,3.0,.55,34,1.2) for i in range(2)]
B['pasgeant']=[fin(sat(norme(mord(mel(.9,(vite(N(pasg,i),.8),1.,0),(grave(80,28,.4),1.,0)),.5,2.2,2.5),1.6),1.3),.9,.3) for i in range(3)]
# ---- signaux d'esquive, réception, pas
B['alerte']=[fin(norme(f(vite(N(cloche,0),2.6),'high',900),.8),.42,.3)]
verre=fam(K+'impact_glass_heavy_*.ogg');verl=fam(K+'impact_glass_light_*.ogg');verm=fam(K+'impact_glass_medium_*.ogg')
B['miroir']=[fin(sat(norme(mord(mel(.95,(vite(N(verl,i),1.3),.35,0),(vite(N(mou,i),.9),.5,.075),(vite(N(verre,i),.92),1.,.10),(vite(N(verm,i),.8),.7,.13),*[(vite(N(verl,int(rg.integers(5))),rg.uniform(1.1,1.8)),rg.uniform(.12,.4),.16+rg.random()**1.5*.55) for _ in range(9)]),.6,1.2,1.1),1.5),1.3),.95,.3) for i in range(4)]
B['parade']=[fin(sat(norme(mord(mel(.9,(f(N(choc,i),'high',500),1.1,0),(vite(N(metal,i),1.15),1.,0),(vite(N(metal,i+2),1.9),.5,.002),(env(vite(N(cloche,i),2.2),.30),.45,.004),(vite(N(poing,i),1.),.8,0)),.5,1.5,1.6),1.9),1.6),.9,.4) for i in range(3)]
B['tranche']=[fin(sat(norme(mord(mel(.7,(norme(f(vite(S[i%len(S)],1.25),'high',500)),.8,0),(env(f(N(choc,i),'high',1400),.16),.8,.05),(vite(N(mine,i),1.25),.7,.05),(vite(N(pierre,i),.8),.6,.09)),.5,1.4,1.8),1.6),1.4),.7,.2) for i in range(3)]
B['parfait']=[fin(norme(mel(1.5,(vite(N(cloche,1),.72),1.,0),(vite(N(cloche,2),1.08),.5,.02),(grave(210,36,.9),1.1,0),(norme(vite(S[0][::-1],.6)),.45,0)),1.),1.5,.8)]
B['touche']=[fin(sat(norme(mord(mel(.4,(vite(N(poing,i),.9),1.,0),(N(fam(C+'hit-mail-*.mp3'),i),.55,.004),(grave(140,50,.18),.9,0)),.4,1.7,2.),1.9),1.5),.4) for i in range(3)]
B['sol']=[fin(norme(mel(.35,(vite(N(mou,i),.9),1.,0),(grave(110,48,.12),.2,0)),.9),.35) for i in range(3)]
B['pas']=[fin(norme(f(x,'high',90),.8),.24) for x in map(debut,fam(K+'footstep_concrete_*.ogg'))]
B['saut']=[fin(norme(f(vite(x,.9),'high',180),.6),.28) for x in KI[:3]]
# ---- ombres, tireurs, golems
LR=D+'/Low-Ruins/';lb=lire(LR+'sons/banque.ogg');lx=json.load(open(LR+'src/banque.json'));Z=lambda n,i:(lambda q:norme(lb[int(q[0]*SR):int((q[0]+q[1])*SR)]))(lx[n][i%len(lx[n])])
B['ombre']=[fin(norme(mel(.8,(vite(Z('insecte',i),1.5),.7,0),(f(vite(G[i%4][::-1],1.1),'high',200),.9,.02),(vite(Z('machoire',i),1.4),.5,.08)),.8),.8,.3) for i in range(3)]
B['surprise']=[fin(sat(norme(mel(1.,(vite(Z('machoire',i),.9),1.,0),(vite(Z('grogne',i),1.55),.9,0),(f(vite(Z('machoire',i+1),1.5),'high',700),.9,.03),(grave(170,40,.3),.4,0)),1.5),1.4),1.,.4) for i in range(3)]
B['encre']=[fin(sat(norme(mord(mel(.95,(vite(Z('gargouille',i),1.7),.8,.05),(vite(N(mou,i),.7),1.,0),(vite(N(broie,i),1.1),.6,0),(vite(Z('insecte',i),2.1),.5,.06),(grave(150,36,.25),1.,0)),.5,1.6,1.6),1.8),1.4),.95,.4) for i in range(3)]
mos=[x[i-60:] for n_ in sorted(glob.glob(F+'Prepared SFX/Mosin Nagant/*.wav'))[:6] for x in(lire(n_),) for i in coups(x)[:1]]
B['fusil']=[fin(sat(norme(mord(mel(1.3,(f(norme(vite(mos[i%len(mos)],1.)[:SR]),'high',110),1.,0),(f(norme(loin[i%len(loin)][:2*SR]),'low',3800),.9,.02),(grave(140,46,.2),.6,0)),.4,1.5,1.2),2.1),1.6),1.3,.5) for i in range(3)]
B['roc']=[fin(sat(norme(mord(mel(1.3,(vite(Z('eboulis',i),1.25),1.,0),(vite(G[i],.55),.8,.0),(vite(N(mine,i),.6),.9,0),(grave(90,30,.4),.6,0)),.35,2.2,2.6),1.7),1.4),1.3,.4) for i in range(2)]
B['renvoi']=[fin(sat(norme(mord(mel(.7,(f(N(choc,i),'high',900),1.2,0),(vite(N(cloche,i),2.9),.5,.0),(vite(N(pierre,i),1.7),.5,.03),(vite(N(metal,i),1.8),.9,0)),.5,1.4,1.9),1.8),1.5),.7,.3) for i in range(3)]
B['feu']=[fin(norme(f(vite(x,.7),'low',1500),.7),.5,.3) for x in G[:2]]
# ---- écriture
tout=[];ix={};t=.05;tout.append(np.zeros((int(t*SR),2)))
for n,L in B.items():
    ix[n]=[]
    for x in L:ix[n].append([round(t,4),round(len(x)/SR,4)]);b=np.zeros((int(.05*SR),2));tout+= [x,b];t+=(len(x)+len(b))/SR
y=np.clip(np.concatenate(tout),-1,1).astype('f4');os.makedirs(ICI,exist_ok=True);subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libvorbis','-q:a','5',ICI+'/banque.ogg'],input=y.tobytes(),check=True);json.dump(ix,open(ICI+'/banque.json','w'),separators=(',',':'))
print(f'{t:.1f} s, {os.path.getsize(ICI+"/banque.ogg")//1024} Ko')
if __name__=='__main__':
    for n,L in B.items():
        x=L[0].mean(1);q=np.abs(np.fft.rfft(x[:int(.25*SR)],SR))**2;fr=np.arange(len(q));s=q.sum();print(f'{n:14s} x{len(L)} {len(x)/SR:.2f}s crete {np.abs(L[0]).max():.2f} rms50ms {np.sqrt((x[:2400]**2).mean()):.2f} rms.3-.6s {np.sqrt((x[14400:28800]**2).mean()) if len(x)>14400 else 0:.3f}  <150:{q[:150].sum()/s:.2f} <800:{q[150:800].sum()/s:.2f} <4k:{q[800:4000].sum()/s:.2f} >4k:{q[4000:].sum()/s:.2f}')
