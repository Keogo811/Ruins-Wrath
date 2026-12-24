# Lycoris : la musique de l'ouverture, en trois couches jouées ensemble (fond, course, combat). Le jeu règle leur volume selon l'action.
import sys,time,subprocess,numpy as np,soundfile as sf
from morceaux import *
from orch import *
from orch import filt
from compo import I,n
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from scipy.signal import fftconvolve
BPM=144;MES=40;T_=MES*4*60/BPM
A=[('Dm',8),('Bb',8),('F',8),('C',8)];A2=[('Dm',8),('Bb',8),('Gm',8),('A',8)]
B=[('Dm',4),('C/E',4),('F',4),('Bb',4),('Gm',4),('Dm/F',4),('A',8)];C_=[('Bb',4),('C',4),('Dm',4),('F/A',4),('Bb',4),('C',4),('Asus4',4),('A',4)]
ch=A+A2+B+B+C_;tA,tB,tC=0,64,128
MA='A4/6 D5/2 | F5/6 D5/2 | C5/6 A4/2 | G4/4 E5/4 | D5/6 A5/2 | F5/4 D5/4 | Bb4/4 G5/4 | E5/4 C#5/4'
MB1='D5/1.5 F5/.5 A5/2 | G5/1.5 E5/.5 C5/2 | A5/1.5 G5/.5 F5/1 C5/1 | D5/3 F5/1 | G5/1.5 A5/.5 Bb5/2 | A5/2 F5/2 | E5/3 C#5/1 | A4/4'
MB2='D5/1.5 F5/.5 A5/2 | G5/1.5 E5/.5 C5/2 | A5/1.5 G5/.5 F5/1 C5/1 | D5/3 F5/1 | G5/1.5 A5/.5 Bb5/2 | A5/2 D5/2 | E5/1 A5/1 C#6/2 | A5/4'
MC='F5/2 D5/1 F5/1 | G5/3 E5/1 | A5/2 D5/1 A5/1 | C6/4 | D6/2 C6/1 Bb5/1 | G5/2 C6/2 | D6/2 A5/2 | C#6/3 r/1'
def fond():
    M=Morceau(BPM,T_,3);nappe(M,ch,0,lambda t:.34 if t<64 else .44)
    motif(M,'harpe','harpe',ch,0,[0,2,4,5,6,5,4,2],.5,38,.50,(1.1,.75,.9,.75),d=3)
    motif(M,'pno','piano',A+A2,0,[None,None,None,4,None,None,5,None],.5,62,.38,d=3);melodie(M,'violon','solo',MA,0,.62,lie=.15);melodie(M,'violon','solo',MB1+' | '+MB2+' | '+MC,64,.60,lie=.12)
    melodie(M,'cor','cuivres','D4/8 D4/8 C4/8 C4/8 D4/8 D4/8 D4/8 C#4/8',0,.34)
    for t in range(0,160,8):f(M,'gc',t,.42);f(M,'gc',t+1,.26)
    return M
def course():
    M=Morceau(BPM,T_,4);motif(M,'vcls','ostinato',ch,0,[0,0,2,0,1,0,2,1],.5,38,.62,(1.2,.75,.95,.75));motif(M,'alts','ostinato',ch,0,[0,2,1,2,3,2,1,2],.5,55,.50,(1.1,.7,.9,.7))
    basses(M,ch,0,(0,1.5,3),.72);g=np.random.default_rng(5)
    for b in range(MES):
        t=4*b
        for o,v in((0,.80),(1.5,.55),(3,.62)):f(M,'taiko',t+o,v)
        for o in np.arange(0,4,.5):f(M,'tak',t+o,.20+.16*(o%2==1)+.06*g.random())
        f(M,'cadre',t+2,.55);f(M,'cadrem',t+3.5,.45);f(M,'tamb',t+2,.35)
        if b%8==7:rouler(M,'perc','taiko',t+2,t+4,.3,.8,.25)
    for t in(0,64,128):crash(M,t,.42)
    return M
def combat():
    M=Morceau(BPM,T_,6);motif(M,'vlns','ostinato',ch,0,[0,1,2,1,3,1,2,1],.25,67,.58,(1.2,.7,.9,.7))
    S=satb([c for c,_ in ch],None,((60,74),(53,69),(46,60),(34,46)));t=0
    for (c,d),(s,a,te,b) in zip(ch,S):
        for k in range(int(d//4)):
            u=t+4*k
            for o,e,v in((0,1.2,.92),(1.5,.45,.75),(2,.9,.85),(3.5,.45,.7)):M.j('cuivres',I('tbns' if e<1 else 'tbn'),u+o,[te,b],e,v)
            M.j('cuivres',I('tub'),u,[b],3.6,.75);M.j('perc',I('timb'),u,ton(b,41),0,.9);M.j('perc',I('timb'),u+2.5,ton(b,41),0,.6);M.j('perc',I('timb'),u+3,ton(b,41),0,.7)
        t+=d
    for k,v in(('cor',.90),('vln',.72)):melodie(M,k,'chant',MA,0,v,-12 if k=='cor' else 0);melodie(M,k,'chant',MB1+' | '+MB2+' | '+MC,64,v,-12 if k=='cor' else 0)
    melodie(M,'tpt','chant',MB2+' | '+MC,96,.70)
    for b in range(MES):
        t=4*b
        for o,v in((0,1.),(.75,.6),(1.5,.8),(2.5,.7),(3,.9)):f(M,'gc',t+o,v)
        for o in(1,3):f(M,'cc',t+o,.62);f(M,'frein',t+o,.36)
        if b%2:f(M,'enc',t+2.5,.34)
        if b%4==0:crash(M,t,.72 if b%8==0 else .45,b%16==0)
        if b%8==7:rouler(M,'perc','cc',t+2,t+4,.2,.8,.25)
    return M
VOL=dict(fond=dict(solo=-17,cordes=-20,harpe=-20,piano=-23,cuivres=-25,perc=-20),course=dict(ostinato=-20.5,basses=-19,perc=-16.5,cymb=-25),combat=dict(chant=-16.5,cuivres=-19.5,ostinato=-22.5,perc=-15.5,cymb=-22))
ir=espace(2.2);N=int(T_*SR);R={}
for k,q in(('fond',fond),('course',course),('combat',combat)):
    t0=time.time();M=q();L=M.n+SR*8;sec=np.zeros((L,2),'f4');env=np.zeros((L,2),'f4')
    for p,x in M.P.items():
        z=(filt(x,'highpass',90)+.5*filt(x,'highpass',1600))[:M.n];e=z[:len(z)//8820*8820].reshape(-1,8820,2);e=np.sqrt((e**2).mean((1,2)));e=e[e>e.max()*.03];v=10**((VOL[k][p]-20*np.log10(np.percentile(e,85)+1e-9))/20);x=x*v;sec+=x;env+=filt(x,'highpass',140)*(.5 if p in('solo','harpe','chant') else .06 if p=='basses' else .3)
    w=np.stack([fftconvolve(env[:,c],ir[:,c])[:L] for c in(0,1)],1);y=filt(sec+w*.9,'highpass',28);y=y+.42*filt(y,'highpass',3000,1)+.2*filt(y,'highpass',7000,1)
    # la queue rejoint le début : la boucle n'a pas de couture
    o=y[:N].copy();q_=y[N:];o[:len(q_)]+=q_;R[k]=o;print(k,round(time.time()-t0),'s',list(M.P),flush=True)
# un seul réglage de niveau et un seul limiteur pour la somme : les couches restent équilibrées entre elles
S=sum(R.values());kk=filt(S,'highpass',90);lo=20*np.log10(np.sqrt((kk**2).mean()));g=10**((-15.5-lo)/20);S=S*g;pk=np.abs(S).max(1);lim=np.minimum(1,.93/np.maximum(pk,1e-6));lim=uniform_filter1d(minimum_filter1d(lim,661),661)
import os;os.makedirs('envoi/lycoris',exist_ok=True)
for k in R:
    y=np.clip(R[k]*g*lim[:,None],-.97,.97);sf.write(f'envoi/lycoris/{k}.wav',y,SR,subtype='PCM_16');subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'envoi/lycoris/{k}.wav','-c:a','libvorbis','-q:a','4',f'envoi/lycoris/lycoris-{k}.ogg'],check=True);print(k,'rms',round(20*np.log10(np.sqrt((y**2).mean())),1),'pic',round(float(np.abs(y).max()),2),'ogg',sf.info(f'envoi/lycoris/lycoris-{k}.ogg').frames,N,os.path.getsize(f'envoi/lycoris/lycoris-{k}.ogg')//1024,'Ko')
print('limiteur',round(float(lim.min()),2),round(float((lim<.99).mean()),3),'saut de boucle',[round(float(np.abs(R[k][0]-R[k][-1]).max()*g),4) for k in R])
