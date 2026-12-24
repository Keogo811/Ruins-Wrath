"""Monte sons/recit.ogg et sons/recit.json : ambiances et bruits de la mise en scène (sources dans sons/SOURCES.md).
Usage : python outils/recit.py DOSSIER_DES_MIROIRS DOSSIER_KENNEY"""
import sys,os,glob,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt
SR=48000;D,K=sys.argv[1:3];ICI=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','sons');rg=np.random.default_rng(5);AL=lambda a,b:rg.uniform(a,b)
def lire(n,a=0,d=None,base=None):
    r=sorted(glob.glob((base or D+'/*')+'/'+n,recursive=True))
    if not r:raise SystemExit('introuvable : '+n)
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',r[0],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').astype(float)
f=lambda x,t,*h,o=2:sosfilt(butter(o,h if len(h)>1 else h[0],t,fs=SR,output='sos'),x)
haut=lambda x,k:np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
bruit=lambda n:rg.standard_normal(n)
def norme(x,g):e=np.sqrt(np.convolve(x**2,np.ones(2400)/2400,'same'));x=x*g/(np.percentile(e,95)+1e-9);return np.tanh(x) if np.abs(x).max()>.95 else x
def fondu(x,a=.005,b=.1):x=x.copy();n,m=int(a*SR),int(b*SR);x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def boucle(x,c=1.5): # la fin se fond dans le début : aucune couture
    n=int(c*SR);w=np.linspace(0,1,n);y=x[:-n].copy();y[:n]=y[:n]*np.sqrt(w)+x[-n:]*np.sqrt(1-w);return y
def poser(L,d):
    y=np.zeros(int(d*SR))
    for t,x,v in L:a=int(t*SR);m=min(len(x),len(y)-a);y[a:a+m]+=x[:m]*v
    return y
def salle(x,d=1.6,g=.25):n=int(d*SR);r=bruit(n)*np.exp(-np.arange(n)/SR/(d/5));r=f(r,'band',200,5000);y=np.append(x,np.zeros(n));w=np.fft.irfft(np.fft.rfft(y,2*len(y))*np.fft.rfft(r,2*len(y)))[:len(y)];return y+w/np.abs(w).max()*np.abs(x).max()*g
G=lambda t,i:lire(f'**/impact_{t}_00{i}.ogg',base=K);B={};bo=set()
B['oiseaux']=norme(boucle(f(lire('ambient-bird-sounds/*.ogg',2,26),'high',500)),.10)+0;B['fontaine']=norme(boucle(f(lire('park-ambiences/park_ambience_river.wav',60,13),'high',160)),.10);B['vent']=norme(boucle(f(lire('park-ambiences/park_ambience_wind.wav',36,20),'high',70)),.13)
n=int(12*SR);t=np.arange(n+int(1.5*SR))/SR;B['chute']=norme(boucle(f(bruit(len(t)),'band',140,1400)*(1+.35*np.sin(t*1.9)+.2*np.sin(t*4.7))+.35*f(bruit(len(t)),'band',2500,7000)),.17)
B['oeil']=norme(boucle(sum(np.sin(2*np.pi*h*t+q)*(1+.4*np.sin(t*w)) for h,q,w in((41,0,.5),(61.5,1,.7),(82.4,2,.4),(98,.4,.9)))+.5*f(bruit(len(t)),'band',40,130)),.16);bo|={'oiseaux','fontaine','vent','chute','oeil'}
c=lire('heartbeat-single-sound/*',0,1.2);B['coeur']=fondu(norme(f(c,'low',900),.26))
def verre(n,d,k0,k1):return poser([(abs(rg.normal(0,d/3))*(i>3),haut(G(['glass_heavy','glass_medium','glass_light'][i%3],i%5),AL(k0,k1)),AL(.4,1)*(1 if i<8 else .6)) for i in range(n)],d+1.6)
boum=lambda d,h:np.sin(2*np.pi*np.cumsum(h*np.exp(-np.arange(int(d*SR))/SR*3)+26)/SR)*np.exp(-np.arange(int(d*SR))/SR*3.2)
B['cielbrise']=fondu(norme(salle(verre(90,2.6,.32,.95)+np.pad(boum(3,90)*1.3,(0,int(4.2*SR)-3*SR)),2.4,.4),.30),.001,.8)
B['fissure']=[fondu(norme(salle(poser([(AL(0,.35)*(i>0),haut(G('glass_heavy' if i%2 else 'glass_medium',i%5),AL(.35,.6)),AL(.5,1)) for i in range(7)],1.3),1.2,.3),.24),.001,.4) for _ in range(3)]
B['eclats']=[fondu(norme(verre(16,.7,.9,1.7),.13),.001,.4) for _ in range(2)]
gh=lire('ghost-breath/*');z=np.arange(int(2.6*SR))/SR;ch=sum(np.sin(2*np.pi*h*z)*np.exp(-z*a)*v for h,a,v in((880,2.2,1),(1318.5,2.8,.7),(1760,3.4,.5),(2637,4.4,.3)))
B['fantome']=[fondu(norme(salle(poser([(0,f(haut(gh[::-1],1.25),'band',500,5000)*9,1),(.35,haut(ch*(1-np.exp(-z*14)),k)*.10,1)],3.2),2.2,.5),.12),.02,.8) for k in(1.,.891,1.122)]
B['impact']=fondu(norme(salle(poser([(0,boum(2.2,150),1.5),(0,f(bruit(int(.5*SR)),'low',900)*np.exp(-np.arange(int(.5*SR))/SR*14),.9)]+[(AL(.02,.7),haut(G('mining' if i%2 else 'plate_heavy',i%5),AL(.3,.6)),AL(.3,.8)) for i in range(12)],2.8),1.4,.3),.34),.001,.6)
B['petrifie']=norme(boucle(f(poser([(AL(0,6.2),haut(G('mining' if i%3 else 'glass_light',i%5),AL(.45,.9)),AL(.15,.6)) for i in range(120)],7.6),'high',90)+.2*f(bruit(int(7.6*SR)),'band',50,220)),.14);bo.add('petrifie')
B['titre']=fondu(norme(salle(poser([(0,boum(3.4,120),1.6),(0,haut(G('plate_heavy',1),.28),1),(.02,haut(G('glass_heavy',2),.22),.8),(0,haut(G('bell_heavy',0),.42),.7)],3.6),2.8,.5),.34),.001,1.)
B['grille']=fondu(norme(salle(poser([(AL(0,.5)*(i>1),haut(G('metal_heavy' if i%2 else 'plate_heavy',i%5),AL(.4,.8)),AL(.4,1)) for i in range(10)],1.6),1.,.25),.28),.001,.4)
tout=[np.zeros(int(.05*SR))];ix={};p=.05
for k,Q in B.items():
    ix[k]=[]
    for x in(Q if isinstance(Q,list) else [Q]):ix[k].append([round(p,4),round(len(x)/SR,4)]+([1] if k in bo else []));tout+=[x,np.zeros(int(.05*SR))];p+=(len(x)+int(.05*SR))/SR
y=np.clip(np.concatenate(tout),-1,1).astype('f4');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libvorbis','-q:a','3',ICI+'/recit.ogg'],input=y.tobytes(),check=True);json.dump(ix,open(ICI+'/recit.json','w'),separators=(',',':'))
print(f'{p:.1f} s, {os.path.getsize(ICI+"/recit.ogg")//1024} Ko',{k:len(v) for k,v in ix.items()})
