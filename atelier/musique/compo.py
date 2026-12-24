import numpy as np,itertools,sys,os
from orch import *
from types import SimpleNamespace
chanteur=SimpleNamespace(VOY=set('aeiouɑɐɒæɔəɛɜɪʊʌøœyɯɨ'))
N0={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n(s):
    o=int(s[-1]);a=s[1:-1];return 12*(o+1)+N0[s[0]]+a.count('#')-a.count('b')
Q={'':(0,4,7),'m':(0,3,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'sus4':(0,5,7),'sus2':(0,2,7),'dim':(0,3,6),'m9':(0,3,7,14),'add9':(0,4,7,14),'madd9':(0,3,7,14),'5':(0,7),'6':(0,4,7,9),'m6':(0,3,7,9)}
def acc(c):
    """Accord : (classes de hauteurs, basse)."""
    c,_,b=c.partition('/');r=c[0]+(c[1] if len(c)>1 and c[1] in'#b' else '');q=c[len(r):];p=lambda x:(N0[x[0]]+(x[1:]=='#')-(x[1:]=='b'))%12;R=p(r);return [(R+i)%12 for i in Q[q]],p(b) if b else R
def ton(pc,bas):return bas+(pc-bas)%12
def arp(c,bas,k):
    """k-ième note de l'accord en montant depuis bas."""
    pcs=sorted({ton(p,bas) for p in acc(c)[0]});return pcs[k%len(pcs)]+12*(k//len(pcs))
def chant(mel,txt,t0=0,v=.85,tr=0):
    """mel : 'A4/3 r/1 …' (note/temps) ; txt : syllabes phonétiques, '-' = même voyelle, '|' ignoré."""
    S=[x for x in txt.split() if x!='|'];out=[];t=t0;i=0;voy='a'
    for m in mel.split():
        if m=='|':continue
        a,d=m.split('/');d=eval(d) if '.' not in d else float(d)
        if a!='r':
            w=S[i%len(S)];i+=1
            if w=='-':y=voy
            else:y=w;voy=next((c for c in w if c in chanteur.VOY),'a')
            acc_=1.12 if a.endswith('!') else 1;out.append((y.replace('g','ɡ'),n(a.rstrip('!'))+tr,t,d,min(1,v*acc_)))
        t+=d
    return out,t,i,len(S)
def satb(ch,haut=None,amb=((62,79),(55,71),(48,66),(40,57)),dep=None):
    prev=dep;R=[]
    for k,c in enumerate(ch):
        pcs,b=acc(c);best=None
        S=[haut[k]] if haut and haut[k] else [m for m in range(*amb[0]) if m%12 in pcs]
        B=[m for m in range(*amb[3]) if m%12==b];A=[m for m in range(*amb[1]) if m%12 in pcs];T_=[m for m in range(*amb[2]) if m%12 in pcs]
        for s,a,t,ba in itertools.product(S,A,T_,B):
            if not(s>a>t>ba) or s-a>12 or a-t>12:continue
            x=(s,a,t,ba);co=5*len(set(pcs[:3])-{q%12 for q in x})
            if prev:
                co+=sum(abs(i-j)*w for i,j,w in zip(x,prev,(.5,1,1,.35)))
                for i,j in itertools.combinations(range(4),2):
                    if x[i]!=prev[i] and (x[i]-x[j])%12==(prev[i]-prev[j])%12 and (x[i]-x[j])%12 in(0,7):co+=2.5
            else:co+=abs(s-71)*.4+abs(ba-46)*.2
            if best is None or co<best[0]:best=(co,x)
        prev=best[1];R.append(prev)
    return R
COUPES=[]
def voix4(ch,rythme,txt,t0,v=.8,haut=None,**k):
    """ch : [(accord, durée)] ; rythme(i, durée) -> [(décalage, durée)] ; renvoie quatre lignes chantées."""
    A=satb([c for c,_ in ch],haut,**k);L=[[],[],[],[]];S=[x for x in txt.split() if x!='|'];i=0;t=t0;voy='a'
    for q,((c,d),a) in enumerate(zip(ch,A)):
        COUPES.append((t,q==0))
        for o,e in rythme(q,d):
            w=S[i%len(S)];i+=1
            if w=='-':y=voy
            else:y=w;voy=next((z for z in w if z in chanteur.VOY),'a')
            for p in range(4):L[p].append((y.replace('g','ɡ'),a[p],t+o,e,v))
        t+=d
    return L,A
def secondes(L,b):return [(a,m,t*b,d*b,v) for a,m,t,d,v in L]
# les lignes chantées sont confiées aux instruments par instrumental.py
def poser_choeur(M,L,**k):raise NotImplementedError
def poser_solo(M,L,**k):raise NotImplementedError
_I={}
def I(k):
    if k in _I:return _I[k]
    O='Aerophones/Edge-blown Aerophones/Pipe Organ/';P=V+'Percussion/';G=V+'VSCO 1 Percussion/drums/other/ethnic/giant/';M_='VCSL/Membranophones/Struck Membranophones/';D='VCSL/Idiophones/Struck Idiophones/'
    T=dict(
     vln=lambda:Inst(V+'Strings/Violin Section/susVib/*',.9,-.35,.8,.35,.07,.35),vlnt=lambda:Inst(V+'Strings/Violin Section/Trem/*',.8,-.35,.8,.35,.05,.3),vlns=lambda:Inst(V+'Strings/Violin Section/Spic/*',.95,-.4,.7,.28,0,.22),
     alt=lambda:Inst(V+'Strings/Viola Section/susvib/*',.8,.15,.8,.35,.07,.35),alts=lambda:Inst(V+'Strings/Viola Section/spic/*',.9,.18,.7,.28,0,.22),
     vcl=lambda:Inst(V+'Strings/Cello Section/susvib/*',.95,.35,.8,.32,.06,.35),vcls=lambda:Inst(V+'Strings/Cello Section/spic/*',1.05,.35,.7,.25,0,.22),
     cb=lambda:Inst(V+'Strings/Solo Contrabass/SusVib/*',.9,.3,.6,.2,.05,.3),cbs=lambda:Inst(V+'Strings/Solo Contrabass/Spic/*',1.,.3,.6,.2,0,.2),violon=lambda:Inst(V+'Strings/Solo Violin/Arco Vib/*',.8,-.12,.6,.4,.05,.3),
     cor=lambda:Inst(V+'Brass/F Horn/sus/*',.9,-.3,1,.5,.04,.35),cors=lambda:Inst(V+'Brass/F Horn/stac/*',.95,-.3,1,.45,0,.25),tbn=lambda:Inst(V+'Brass/Tenor Trombone/sus/*',.95,.3,1,.4,.02,.25),tbns=lambda:Inst(V+'Brass/Tenor Trombone/stac/*',1.05,.3,1,.4,0,.2),
     tpt=lambda:Inst(V+'Brass/Trumpet/sus/*',.75,.15,1,.45,.02,.25),tpts=lambda:Inst(V+'Brass/Trumpet/stac/*',.8,.15,1,.4,0,.2),tub=lambda:Inst(V+'Brass/Tuba/sus/*',.9,.2,1,.35,.02,.25),
     htb=lambda:Inst(V+'Woodwinds/Oboe/Vib/*',.7,.1,.6,.4,.03,.2),flu=lambda:Inst(V+'Woodwinds/Flute/susvib/*',.7,-.1,.6,.45,.03,.2),
     org=lambda:Inst(C+O+'Loud/*',.85,0,1,.4,.0,.35),orgp=lambda:Inst(C+O+'Loud Pedal/*',1.,0,1,.3,.0,.4),orgq=lambda:Inst(C+O+'Quiet/*',.8,0,1,.45,.02,.45),orgqp=lambda:Inst(C+O+'Quiet Pedal/*',.9,0,1,.35,.02,.45),
     pno=lambda:Inst(C+'Chordophones/Zithers/Grand Piano, Steinway B/Sus/*',1.,0,.9,.3,0,.5),harpe=lambda:Inst(C+'Chordophones/Composite Chordophones/Concert Harp/*',.9,-.45,.8,.4,0,.8),
     koto=lambda:Inst(F+'koto-mp3/*',.9,-.3,1,.25,0,.4),sham=lambda:Inst(F+'shamisen-mp3/*',.95,.28,1,.18,0,.2),shaku=lambda:Inst(F+'shakuhachi-mp3/*',.8,-.05,1,.5,.02,.25),santur=lambda:Inst(F+'dulcimer-mp3/*',.8,-.35,1,.3,0,.6),tranh=lambda:Inst(C+'Chordophones/Zithers/Dan Tranh/Normal/*',.8,.4,.8,.3,0,.5),
     ahh=lambda:Inst(F+'choir_aahs-mp3/*',.8,0,1,.5,.12,.5),ooh=lambda:Inst(F+'voice_oohs-mp3/*',.8,0,1,.55,.15,.5),cloche=lambda:Inst(F+'tubular_bells-mp3/*',.8,.2,1,.55,0,1.5),
     timb=lambda:Timbales(1.),
     taiko=lambda:Coup([G+'mallet/*pp_1.wav',G+'sticks/*mf_*.wav',G+'mallet/*mf_1.wav',G+'mallet/*_f_1.wav',G+'mallet/*ff_*.wav'],1.,-.1,.38,.72),tak=lambda:Coup([G+'sticks/*_p_1.wav',G+'sticks/*mp_1.wav',G+'sticks/*mf_*.wav',G+'sticks/*_f_*.wav',G+'sticks/*fff_1.wav'],.75,.3,.3,.95),bord=lambda:Coup([G+'*rimshot*.wav'],.5,.4,.3),
     gc=lambda:Coup([P+f'BDrumNewhit_v{i}_*.wav' for i in range(1,8)],1.,0,.35,.88),
     cadre=lambda:Coup([M_+f'Frame Drum/HDrumL_Hit_v{i}_*.wav' for i in(2,3)],.9,-.2,.3),cadrem=lambda:Coup([M_+f'Frame Drum/HDrumS_HitMuted_v{i}_*.wav' for i in(2,3)],.6,.3,.25),
     doum=lambda:Coup([M_+f'Darbuka/Darbuka_1_hit_vl{i}_*.wav' for i in(1,2)],.8,.2,.22),tek=lambda:Coup([M_+f'Darbuka/Darbuka_3_hit_vl{i}_*.wav' for i in(1,2)],.6,.35,.22),ka=lambda:Coup([M_+f'Darbuka/Darbuka_4_hit_vl{i}_*.wav' for i in(1,2)],.5,.1,.22),
     enc=lambda:Coup([P+f'Anvil_Hit1_v{i}_Sum.wav' for i in(1,2,3)],.55,-.35,.4),frein=lambda:Coup([P+f'BrakeDrum1_Hammer_v{i}_Sum.wav' for i in(1,2,3)],.5,.4,.35),
     crash=lambda:Coup([P+f'*cymbal-crash1_{i}*.wav' for i in('pp','mp','mf','ff')],.75,-.2,.35),monte=lambda:Coup([P+'susCymb1-cresc-Long*.wav'],.6,.25,.35),montec=lambda:Coup([P+'susCymb1-cresc-Short*.wav'],.55,.25,.35),gong=lambda:Coup([P+f'gongHit_{i}*.wav' for i in('p','mf','f','fff')],.8,.1,.4),
     cc=lambda:Coup([P+f'Snare2-HitSN_v{i}_*.wav' for i in(1,3,5,7,9)],.6,.05,.3,.9),tamb=lambda:Coup([P+f'Tamb1-Hit_v{i}_*.wav' for i in(1,2)],.35,.45,.3),grelot=lambda:Coup([P+'Sleighbells_Hit*.wav'],.35,-.4,.35))
    _I[k]=T[k]();return _I[k]
def rouler(M,nom_,k,t0,t1,v0,v1,pas=.125,mi=None):
    for t in np.arange(t0,t1,pas):q=(t-t0)/(t1-t0);M.j(nom_,I(k),t,mi,1.2,v0+(v1-v0)*q**1.4,hum=.004)
def nappe(M,ch,t0,v=.5,quoi=('vln','alt','vcl'),basse='cb',piste='cordes',haut=None,rep=None):
    """Accords tenus aux cordes, conduits comme un choeur."""
    A=satb([c for c,_ in ch],haut,((64,84),(57,74),(48,66),(36,52)));t=t0
    for (c,d),(s,a,te,b) in zip(ch,A):
        vv=v(t) if callable(v) else v
        if 'vln' in quoi:M.j(piste,I('vln'),t,[s],d+.1,vv);M.j(piste,I('vln'),t,[a],d+.1,vv*.9)
        if 'alt' in quoi:M.j(piste,I('alt'),t,[a,te+12 if te<53 else te],d+.1,vv*.9)
        if 'vcl' in quoi:M.j(piste,I('vcl'),t,[te if te<62 else te-12,b+12 if b<40 else b],d+.1,vv)
        if basse:M.j(piste,I(basse),t,[b],d+.1,vv)
        t+=d
    return A
def orgue(M,ch,t0,v=.8,fort=True,rep=1,ped=True):
    A=satb([c for c,_ in ch],None,((67,86),(60,77),(52,68),(36,49)));t=t0
    for (c,d),(s,a,te,b) in zip(ch,A):
        M.j('orgue',I('org' if fort else 'orgq'),t,[s,a,te],d-.02,v,hum=.002)
        if fort:M.j('orgue',I('orgq'),t,[s+12 if s<82 else s,te+12],d-.02,v*.6,hum=.002)
        if ped:M.j('orgue',I('orgp' if fort else 'orgqp'),t,[b],d-.02,v,hum=.002)
        t+=d
    return A
def boucle(ch,k):return ch*k
def duree(ch):return sum(d for _,d in ch)
