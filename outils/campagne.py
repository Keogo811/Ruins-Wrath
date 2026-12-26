"""Sons de la campagne : répliques de Kitsune (Kokoro-82M, Apache 2.0), rumeur de la foule, mer, fête, tous synthétisés ici.
Usage : python outils/campagne.py DOSSIER_DU_MODELE  -> sons/campagne.ogg et sons/campagne.json"""
import sys,json,subprocess,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from kokoro_onnx import Kokoro
M=sys.argv[1];k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin');SR=24000;R=np.random.RandomState(4);B={}
fl=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
nor=lambda x,p=.8:x/(np.abs(x).max()+1e-9)*p
def salle(x,d=.9,m=.16):n=int(SR*d);h=R.randn(n)*np.exp(-np.arange(n)/SR*6/d);h=fl(h,300,5000);w=fftconvolve(np.r_[x,np.zeros(n)],h);w=w[:len(x)+n];return np.r_[x,np.zeros(n)]+nor(w,np.abs(x).max()*m*2)
def voix(t,vit=.92,v='bf_emma'):x,sr=k.create(t,voice=v,speed=vit,lang='en-gb' if v[0]=='b' else 'en-us');return x
# ---- Kitsune : claire tant qu'elle n'a pas de masque à gaz, étouffée ensuite
L=dict(mer='So this is the sea. It is louder than I was told.',merci='You are kind.',ciel='The sky... is looking at us.',derriere='Stay behind me.',pierre='Stone. And yet, it screamed.',tombe='That fell from the eye.',soldats='Soldiers. From another world.',quoi='And what are you?',vois='I see.',prete='Old blade. New manners.',courez='Run. Do not look back.',assez='No one else turns to stone today.',merci2='They live. That is enough.',monstre='He makes no difference between them.',non='No.')
for n,t in L.items():
    x=voix(t,.90 if n!='non' else .8);
    if n in('prete','courez','assez','merci2','monstre','non'):x=fl(x,240,3600,3);x=x+.25*np.tanh(x*4)*.3
    B['k_'+n]=[nor(salle(fl(x,90,10500),.7,.10 if n not in('soldats','quoi','vois','tombe') else .30),.85)]
# ---- la rumeur du marché : vingt voix qui parlent en même temps, de loin
VO=['am_adam','am_michael','bm_george','bm_lewis','af_bella','af_sarah','bf_isabella','am_eric','am_onyx','af_nicole'];PH=['Fresh figs, sweet figs, two for a coin!','Mind the cart, mind the cart!','And then he told me, no, I said, never again.','Olives! Oil! The best oil on the coast!','Have you seen my brother? He went to the harbour.','That is far too much for a fish.','Come and dance, the music has started!','Wine from the islands, taste it, taste it.','The ship is in, the ship is in!','Look at that armour, look at that hair.']
n=int(SR*14);foule=np.zeros(n)
for i in range(34):
    x=voix(PH[i%10],R.uniform(.85,1.2),VO[R.randint(10)]);x=resample_poly(x,100,int(R.uniform(88,114)));x=nor(x,R.uniform(.12,.5));o=R.randint(n);
    for j in range(0,len(x),n):
        s=x[j:j+n];ix=(o+np.arange(len(s)))%n;foule[ix]+=s
B['foule']=[nor(fl(foule,220,2600)+.0,.6)]
cri=np.zeros(int(SR*3.2))
for i in range(16):
    x=voix(['Look! Look at the sky!','Run! Run!','No, no, no!','What is that?'][i%4],R.uniform(1.1,1.4),VO[R.randint(10)]);x=nor(x,R.uniform(.2,.6));o=R.randint(int(SR*1.4));m=min(len(x),len(cri)-o);cri[o:o+m]+=x[:m]
B['panique']=[nor(fl(cri,260,4200),.75)]
for q,(t,v) in dict(crieur=('The ship is in! Welcome, travellers!','bm_george'),marchand=('For you, traveller. A gift. It is festival day!','bm_lewis')).items():B[q]=[nor(salle(fl(voix(t,1.0,v),110,8000),.6,.12),.8)]
# ---- la mer contre le quai
t=np.arange(int(SR*12))/SR;b=R.randn(len(t));env=.35+.65*np.clip(np.sin(2*np.pi*t/4),0,1)**2+.3*np.clip(np.sin(2*np.pi*t/3+1),0,1)**3;mer=fl(b,120,900)*env+.35*fl(b,900,5200)*env**2.2
B['mer']=[nor(mer,.5)]
B['bois']=[nor(sum(np.r_[np.zeros(int(SR*o)),(lambda u:np.sin(2*np.pi*(f*u+14*np.sin(2*np.pi*2.3*u)))*np.exp(-((u-.35)/.22)**2)*(.5+.5*np.sign(np.sin(2*np.pi*31*u))))(np.arange(int(SR*(1.8-o)))/SR)][:int(SR*1.8)] for o,f in((0,170),(.5,140))),.4)]
# ---- la fête : lyre, hautbois double et tambours, une danse à sept temps
bpm=138;c8=60/bpm/2;N=14*8;tot=int(SR*N*c8);mu=np.zeros(tot+SR*2);D=[0,2,3,5,7,9,10,12,14,15,17,19];fr=lambda d,o=0:293.66*2**((D[d%12]+12*(d//12)+12*o)/12)
def corde(f,d=.9,a=.3):
    p=int(SR/f);x=R.uniform(-1,1,p);o=np.zeros(int(SR*d))
    for i in range(0,len(o),p):m=min(p,len(o)-i);o[i:i+m]=x[:m];x=.996*.5*(x+np.roll(x,1))
    return o*a
def hautbois(f,d,a=.16):u=np.arange(int(SR*d))/SR;v=1+.006*np.sin(2*np.pi*5.6*u);e=np.minimum(1,u/.025)*np.minimum(1,(d-u)/.05);return a*e*sum(np.sin(2*np.pi*f*h*u*v)*w for h,w in((1,.7),(2,.55),(3,.5),(4,.28),(5,.2),(6,.1)))
def tamb(f,d,a):u=np.arange(int(SR*d))/SR;return a*(np.sin(2*np.pi*(f*u+f*.10*(1-np.exp(-u*26))))*np.exp(-u*11)+.25*R.randn(len(u))*np.exp(-u*60))
def met(x,i):o=int(SR*i*c8);x=x[:len(mu)-o];mu[o:o+len(x)]+=x
ME=[[7,8,9,7,5,7,4],[5,7,8,7,5,4,2],[7,8,9,11,9,8,7],[5,4,5,7,4,2,0]]
for m in range(16):
    for i in range(7):
        q=m*7+i
        met(tamb(78,.5,.55) if i in(0,3) else tamb(190,.18,.26 if i in(5,2) else .12),q);met(corde(fr([0,4,7,4,2,4,7][i]+[0,0,-2,0][m//2%4],-1),.8,.20),q)
        if m>1:
            d=ME[(m//2)%4 if m<12 else (m%4)][i];met(corde(fr(d),.7,.22),q)
            if m%4 in(2,3) or m>=8:met(hautbois(fr(d,0),c8*(1.9 if i in(2,6) else .92),.10),q)
mu[:SR*2]+=mu[tot:tot+SR*2]*np.linspace(1,0,SR*2);B['fete']=[nor(salle(mu[:tot],.5,.10)[:tot],.6)]
# ---- montage : tout bout à bout
P=[];J={};o=0
for n_,l in B.items():
    J[n_]=[]
    for x in l:x=np.asarray(x,'f4');J[n_].append([round(o/SR,4),round(len(x)/SR,4)]);P+=[x,np.zeros(int(SR*.12),'f4')];o+=len(x)+int(SR*.12)
sf.write('/tmp/campagne.wav',np.concatenate(P),SR);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/campagne.wav','-c:a','libvorbis','-q:a','4','sons/campagne.ogg'],check=True);json.dump(J,open('sons/campagne.json','w'));print(o/SR,'s',os.path.getsize('sons/campagne.ogg')//1024,'Ko',list(J))
