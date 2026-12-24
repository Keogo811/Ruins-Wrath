"""Monte sons/voix.ogg et sons/voix.json : la voix de chaque combattant (sources dans sons/SOURCES.md).
Usage : python outils/voix.py DOSSIER_DES_MIROIRS DOSSIER_DES_REPLIQUES"""
import sys,os,glob,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D,KI=sys.argv[1:3];ICI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sons');rg=np.random.default_rng(3)
def lire(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').astype(float)
def tr(n):
    r=sorted(glob.glob(D+'/*/'+n,recursive=True))
    if not r:raise SystemExit('introuvable : '+n)
    return r[0]
def f(x,t,*h,o=2):return sosfilt(butter(o,h if len(h)>1 else h[0],t,fs=SR,output='sos'),x)
def coupe(x,s=.05,av=.015,ap=.10):
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'));a=np.flatnonzero(e>e.max()*s);return x[max(0,a[0]-int(av*SR)):a[-1]+int(ap*SR)].copy()
def norme(x,rms=.17,pic=.97):
    e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same'));x=x*rms/(np.percentile(e,95)+1e-9);p=np.abs(x).max();return np.tanh(x*1.15)/np.tanh(1.15) if p>pic else x
def haut(x,k): # hauteur et taille du corps : k<1 plus grave
    return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
def fondu(x,a=.004,b=.05):
    n,m=int(a*SR),int(b*SR);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m)**1.5;return x
def pic(x,h,q,g): # résonance
    w=2*np.pi*h/SR;al=np.sin(w)/(2*q);A=10**(g/40);b=[1+al*A,-2*np.cos(w),1-al*A];a=[1+al/A,-2*np.cos(w),1-al/A];return sosfilt([[b[0]/a[0],b[1]/a[0],b[2]/a[0],1,a[1]/a[0],a[2]/a[0]]],x)
def peigne(x,ms,g):d=int(ms*SR/1000);y=np.concatenate([x,np.zeros(d*4)]);r=y.copy();[r.__setitem__(slice(d*k,None),r[d*k:]+y[:-d*k]*g**k) for k in(1,2,3)];return r
def bruit(n):return rg.standard_normal(n)
def clapet(g=.35):n=int(.045*SR);t=np.arange(n)/SR;return g*(np.sin(2*np.pi*1150*t)*np.exp(-t/.006)+.6*f(bruit(n),'band',1800,5200)*np.exp(-t/.004))
# masque à gaz : voix enfermée dans le caoutchouc, sifflement du filtre, clapet à la fin
def masque(x,k=.9,dur=1.,siffle=.05,cl=.22):
    x=haut(coupe(x),k);y=f(f(x,'high',190),'low',2900,o=3);y=pic(pic(pic(y,430,2.2,6),1150,3.,8),2300,3.5,5);y=peigne(y,2.3,.38);y=norme(y,.20);y=np.tanh(y*(1.4+dur))/np.tanh(1.4+dur)*.85
    e=np.convolve(np.abs(y),np.ones(1500)/1500,'same');y=y+f(bruit(len(y)),'band',1500,5200)*e*siffle*6;c=clapet(cl);y=np.concatenate([y,np.zeros(int(.03*SR)),c]);return fondu(norme(y,.19),.004,.03)
def heaume(x,k=.94,net=0): # masque de fer du Cuman : métal, un peu de salle
    x=haut(coupe(x),k);y=f(x,'high',85);y=pic(pic(y,760,4,5),1900,5,5);y=peigne(y,3.6,.10 if net else .26);n=int(.16*SR);r=bruit(n)*np.exp(-np.arange(n)/SR/.045);r=np.append(np.convolve(y,f(r,'band',250,3500)),0)[:len(y)+n];r*=np.abs(y).max()/(np.abs(r).max()+1e-9)*(.08 if net else .20);return fondu(norme(np.concatenate([y,np.zeros(n)])+r,.20),.004,.08)
def souffle(d,h0,h1,g,rage=0): # respiration dans le filtre
    n=int(d*SR);t=np.linspace(0,1,n);e=np.sin(np.pi*t**.75)**1.3;b=f(bruit(n),'band',h0,h1);y=b*e;y=pic(pic(y,620,3,8),1700,4,7)
    if rage:y=y*(1+.55*rage*np.sin(2*np.pi*np.cumsum(27+6*np.sin(t*9))/SR));y=y+f(bruit(n),'band',120,320)*e*.5*rage
    return norme(y,g)
def respire(a,b,ga,gb,rage=0):return fondu(np.concatenate([souffle(a,700,4200,ga,rage*.4),clapet(.10+.1*rage),np.zeros(int(.05*SR)),souffle(b,260,1700,gb,rage),clapet(.07)]),.02,.05)
Y=lambda n:lire(tr('male-gruntyelling-sounds/**/'+n+'.wav'));O=lambda n:lire(tr('orc-voice/all_orc_commander_audio_files_0/'+n+'.wav'));L=lambda n:lire(tr('demon-voice/all_demon_lord_audio_files_0/DL '+n+'.wav'));C=lambda t,n:lire(tr(f'female-rpg-voice-starter-pack/**/Type {t}/{n}.wav'));N=lambda n:lire(tr('voice-clip-packs-for-visual-novels-and-rpgs/**/noises/'+n+'.wav'))
B={}
# ---- Brother : aucune voix. Le masque à gaz seul : air forcé dans le filtre, caoutchouc, clapets
def air(d,att,h0,h1,rale=0,dec=1.6,vib=29): # un souffle : attaque nette, puis l'air se vide ; rale : clapet qui bat
    n=int(d*SR);t=np.linspace(0,1,n);a=max(.004,att)/d;e=np.minimum(1,t/a)*np.clip((1-t)/(1-a),0,1)**dec;y=f(bruit(n),'band',h0,h1)*e
    if rale:q=2*np.pi*np.cumsum(vib+5*np.sin(t*7+d*9))/SR;y=y*(1-.75*rale*(.5+.5*np.sin(q))**2)+f(bruit(n),'band',110,360)*e*.8*rale
    return y/(np.sqrt((y**2).mean())+1e-9)
reel=lire(tr('breathing-tired/breathing tired.wav'));reel=f(reel,'high',150,o=3);REEL=[coupe(reel[int(a*SR):int(b*SR)],.08) for a,b in((.25,.95),(1.1,1.75),(1.85,2.65))]
def gaz(L,g,dur=1.2,cl=.2): # L : [instant, souffle, force] ; tout passe dans la cartouche et le caoutchouc
    n=max(int(t*SR)+len(x) for t,x,_ in L);y=np.zeros(n+int(.06*SR))
    for t,x,v in L:y[int(t*SR):int(t*SR)+len(x)]+=x*v
    y=f(f(y,'high',150),'low',3600);y=pic(pic(pic(y,470,2.4,8),1180,3,7),2450,4,5);y=peigne(y,2.3,.34);y=norme(y,.2);y=np.tanh(y*(1+dur))/np.tanh(1+dur)*.85
    for t,x,v in L:
        a=int(t*SR);
        for b,k in((a,.6),(min(len(y)-1,a+len(x)),1.)):c=clapet(cl*k)[:max(0,len(y)-b)];y[b:b+len(c)]+=c
    return fondu(norme(y,g),.003,.04)
rn=lambda i:REEL[i]/(np.sqrt((REEL[i]**2).mean())+1e-9)
B['brother:effort']=[gaz([(0,air(d,.010,260,2600),1),(0,haut(rn(i%3),1.0+.12*(i%4))[:int(d*SR)]*np.linspace(1,0,min(len(haut(rn(i%3),1.0+.12*(i%4))),int(d*SR))),.7)],.17,1.6) for i,d in enumerate((.17,.22,.19,.26,.21,.24))]
B['brother:rage']=[gaz([(0,air(a,a*.6,900,4600,.15,1.),.55),(a+.05,air(b,.015,190,2300,.85,1.1,v),1)],.20,2.4,.3) for a,b,v in((.26,.78,27),(.22,.66,31),(.30,.92,24),(.20,.58,34),(.28,.84,29))]
B['brother:mal']=[gaz([(0,air(.13,.004,300,2400),1.1),(.13+g,air(.34,.20,1100,5200,.3,1.2),.8)],.19,1.8,.32) for g in(.10,.16,.07)]
B['brother:mort']=[gaz([(0,air(.16,.004,300,2400),1.1),(.34,air(.5,.3,1000,4800,.4,1.2),.6),(1.0,air(1.5,.05,170,1500,.9,1.3,17),.9),(2.75,air(.9,.1,150,900,.8,1.6,11),.35)],.18,1.4,.25)]
B['brother:souffle']=[gaz([(0,air(.95+.1*i,.55,800,4300,.06,1.2),.6),(1.12+.1*i,air(1.2+.12*i,.12,240,1700,.12,1.5),1)],.052,.6,.10) for i in range(4)]
B['brother:halete']=[gaz([(0,air(.40+.04*i,.22,900,4600,.25,1.2),.6),(.46+.04*i,air(.52+.05*i,.02,200,2100,.6,1.3,26+i),1)],.115,1.8,.22) for i in range(4)]
# ---- Kitsune : souffle bref, répliques posées
r=lambda n:masque(lire(f'{KI}/{n}.wav'),.985,.35,.03,.12)
B['kitsune:effort']=[masque(C(t,n),.84,.3,.03,.10) for t,n in((3,'attack1'),(3,'attack2'),(3,'jump3'),(2,'attack1'),(2,'attack3'),(3,'attack3'))]
B['kitsune:rage']=[r(n) for n in('suivant','net','fini','precis','insuffisant')]
B['kitsune:parade']=[r(n) for n in('previsible','lent','attendu')]
B['kitsune:peur']=[r(n) for n in('peur','cours')]
B['kitsune:fierte']=[r(n) for n in('jamais','attendu')]
B['kitsune:rire']=[masque(N('small_single_laugh'),.96,.3,.03,.10)]
B['kitsune:mal']=[masque(C(t,n),.84,.4,.04,.10) for t,n in((3,'damaged1'),(3,'damaged3'),(2,'damaged1'))]
B['kitsune:mort']=[masque(N('sigh1'),.92,.3)]
B['kitsune:souffle']=[respire(.80+.1*i,1.25+.1*i,.030,.036) for i in range(3)]
# ---- Cuman : il rit, il se moque
B['cuman:effort']=[heaume(O(n)) for n in('ORC FIGHT','ORC FIGHT 2','ORC FIGHT 3','ORC GRUNT 1','ORC GRUNT 2')]+[heaume(L('DEMON FIGHT GRUNT 1')),heaume(L('DEMON FIGHT GRUNT 2'))]
lg=coupe(L('DEMON LAUGHS'))
B['cuman:rire']=[heaume(O('ORC LAUGH')),heaume(L('DEMON SNIGGER 1')),heaume(L('DEMON SNIGGER 2')),heaume(fondu(lg[:int(2.4*SR)],.004,.5))]
B['cuman:rage']=B['cuman:rire'][:3]+[heaume(O('DIE'))]
B['cuman:parade']=[heaume(O('IS THAT ALL YOU HAVE'),.96,1),B['cuman:rire'][1]]
B['cuman:peur']=[heaume(L('NOWHERE TO RUN'),.96,1),B['cuman:rire'][0]]
B['cuman:fierte']=[heaume(O('I EXPECTED BETTER'),.96,1),heaume(O('MERCY IS FOR THE WEAK'),.96,1),B['cuman:rire'][3]]
B['cuman:mal']=[heaume(L('DEMON GROWL 2')),heaume(L('DEMON GROWL 1')),heaume(O('ORC GRUNT 3'))]
B['cuman:mort']=[heaume(O('ORC DIES'))]
tout=[np.zeros(int(.05*SR))];ix={};t=.05;vu={}
for n,Q in B.items():
    ix[n]=[]
    for x in Q:
        k=id(x)
        if k not in vu:vu[k]=[round(t,4),round(len(x)/SR,4)];tout+=[x,np.zeros(int(.05*SR))];t+=(len(x)+int(.05*SR))/SR
        ix[n].append(vu[k])
y=np.clip(np.concatenate(tout),-1,1).astype('f4');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-q:a','4',ICI+'/voix.ogg'],input=y.tobytes(),check=True);json.dump(ix,open(ICI+'/voix.json','w'),separators=(',',':'))
print(f'{t:.1f} s, {os.path.getsize(ICI+"/voix.ogg")//1024} Ko')
if len(sys.argv)>3:
    import soundfile as sf
    os.makedirs(sys.argv[3],exist_ok=True)
    for n,Q in B.items():
        for i,x in enumerate(Q):sf.write(f'{sys.argv[3]}/{n.replace(":","_")}{i}.wav',x,SR)
