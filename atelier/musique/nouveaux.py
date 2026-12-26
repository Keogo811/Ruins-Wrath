# Deuxième série : onze morceaux entièrement instrumentaux. Mêmes instruments, autres mesures, autres caractères.
import sys,os,time,numpy as np
from morceaux import *
def solo(M,ks,mel,t0,v=.8,tr=0,lie=.1):
    """Une mélodie portée par plusieurs instruments : ks = [(instrument, transposition, force)]."""
    t=t0
    for k,d,g in ks:t=melodie(M,k,'solo_'+k,mel,t0,min(1,v*g),tr+d,lie)
    return t
def cuivres(M,ch,t0,v=.85,tenu=.1,tpt=False,h=None):
    S=satb([c for c,_ in ch],h,((60,76),(55,70),(46,60),(34,46)));t=t0
    for (c,d),(s,a,te,b) in zip(ch,S):
        M.j('cuivres',I('cor'),t,[s,a],d-tenu,v);M.j('cuivres',I('tbn'),t,[te,b],d-tenu,v);M.j('cuivres',I('tub'),t,[b],d-tenu,v*.75)
        if tpt:M.j('cuivres',I('tpt'),t,[s+12 if s<68 else s],d-tenu,v*.7)
        t+=d
    return S
def coups(M,k,t0,nb,L,pas,v=1.,p='perc'):
    """Un motif de percussion : pas = [(temps, force)], répété nb fois toutes les L pulsations."""
    for b in range(nb):
        for o,x in pas:f(M,k,t0+L*b+o,x*(v(b/nb) if callable(v) else v),p=p)
def aah(M,ch,t0,v=.6,k='ahh',h=None):
    S=satb([c for c,_ in ch],h,((64,81),(57,72),(50,65),(43,56)));t=t0
    for (c,d),x in zip(ch,S):M.j('nappe_v',I(k),t,list(x),d,v);t+=d
def saturee(M,ch,t0,riff,v=.8,court=(),bas=24):
    """Basse électrique synthétique : dents de scie désaccordées, saturées."""
    P=np.zeros((M.n+SR*8,),'f4');t=t0
    for c,L in ch:
        r=ton(acc(c)[1],bas)
        for o,i,l in riff:
            if o>=L:continue
            h=440*2**((r+i-69)/12);m=int(l*M.b*SR);x=np.arange(m)/SR;y=sum(((x*h*k+q)%1)*2-1 for k,q in((1,0),(1.006,.3),(2.003,.6),(.5,.1)));y*=np.minimum(1,x/.003)*np.exp(-x*1.8);z=min(400,m);y[-z:]*=np.linspace(1,0,z);a=int((t+o)*M.b*SR);P[a:a+m]+=(y[:len(P)-a]*.3*v).astype('f4')
        t+=L
    y=np.tanh(filt(P,'lowpass',1500)*3.2);y=filt(filt(y,'lowpass',3200),'highpass',38)*.20;M.ajoute('basse',np.stack([y+.25*np.roll(filt(y,'highpass',700),390),y+.25*np.roll(filt(y,'highpass',700),620)],1))
# ------------------------------------------------------------------ 1. Duellum : deux thèmes qui se répondent, puis se superposent
def duellum():
    M=Morceau(146,121,21);A=[('Em',4),('F',4),('Em',4),('Dm',4)];B=[('Em',4),('C',4),('Am',4),('B',4),('Em',4),('F',4),('G',4),('B',4)];T1,T2,T3,T4,T5,T6=16,80,144,176,240,272
    kz='B4/1.5 C5/.5 B4/1 G4/1 | A4/.5 B4/.5 F4/3 | E5/1.5 F5/.5 E5/1 B4/1 | D5/1 A4/3';br=[(0,0,.6),(.75,0,.5),(1.5,1,.45),(2,0,.6),(2.75,0,.4),(3,-1,.5),(3.5,-2,.45)]
    for i,(t,v) in enumerate(((0,1),(2,.6),(3,.7),(4,1),(6,.7),(7,.8),(7.5,.5),(8,1),(10,.7),(11,.7),(12,1),(13,.8),(14,.9),(14.5,.6),(15,1),(15.5,.8))):f(M,'taiko' if i%2 else 'gc',t,v)
    solo(M,[('shaku',0,1.)],'B4/3 C5/1 | r/4 | E5/3 F5/1 | E5/4',0,.8);saturee(M,[('Em',4)]*2,4,[(0,0,1.6),(2,1,1.4)],.6);montee(M,T1,'montec')
    def pouls(t0,nb,v=.8,plein=0):
        coups(M,'taiko',t0,nb,4,((0,1),(.75,.55),(1.5,.8),(2.5,.6),(3,.85)),v);coups(M,'tak',t0,nb,4,[(o,.22+.22*(o%1==.5)) for o in np.arange(0,4,.25 if plein else .5)],v);coups(M,'gc',t0,nb,4,((0,1),(2.5,.6)),v)
        if plein:coups(M,'cc',t0,nb,4,((1,.75),(3,.85)),v);coups(M,'frein',t0,nb,4,((1,.5),(3,.6)),v);[crash(M,t0+4*b,.8 if b%4==0 else .35,b%8==0) for b in range(nb)]
    # elle, puis lui, puis elle
    for k in range(4):
        t=T1+16*k;pouls(t,4,.7+.07*k)
        if k%2==0:
            solo(M,[('shaku',0,1.),('violon',0,.7)],kz,t,.85);motif(M,'koto','koto',A,t,[0,2,3,1,4,2,3,1],.5,64,.6,(1.2,.7,.95,.8),d=1.4);nappe(M,A,t,.3,('alt','vcl'))
            for i,(c,_) in enumerate(A):
                for o,x in((0,0),(.5,12),(1.5,7),(2,0),(3,12),(3.5,7)):M.j('koto',I('sham'),t+4*i+o,ton(acc(c)[1],52)+x,.4,.7)
        else:
            saturee(M,A,t,br,.9)
            for i,(c,_) in enumerate(A):
                r=ton(acc(c)[1],36)
                for o,x,l in br:M.j('cuivres',I('tbns'),t+4*i+o,[r+x,r+x+7],.4,.9);M.j('basses',I('cbs'),t+4*i+o,ton(acc(c)[1],28)+x,.4,.8)
            coups(M,'enc',t,4,4,((2,.7),(3.5,.4)));M.j('cuivres',I('cor'),t+12,[50,57],3.6,.8)
    rouler(M,'perc','taiko',T2-4,T2,.3,1,.25);montee(M,T2)
    def refrain(t0,ch,tr=0,v=.9):
        n_=int(duree(ch)/4);pouls(t0,n_,1,1);cuivres(M,ch,t0,v,tpt=v>.95);nappe(M,ch,t0,.7);motif(M,'vlns','ostinato',ch,t0,[0,2,1,3,2,4,3,1],.5,67+tr,.68,(1.25,.75,.95,.8));saturee(M,ch,t0,[(o,0 if x>0 or x==0 else x,l) for o,x,l in br],.7)
        mel='E5/1.5 G5/.5 B5/2 | A5/1 G5/1 E5/2 | C5/1 E5/1 A5/1.5 G5/.5 | F#5/3 D#5/1 | E5/1.5 G5/.5 B5/1.5 C6/.5 | A5/2 F5/2 | G5/1 D5/1 B5/1 A5/1 | F#5/2 B5/2 '
        for q in range(n_//8):solo(M,[('violon',0,1.),('shaku',0,.85)],mel,t0+32*q,.95,tr)
        for q in range(n_//8):solo(M,[('cor',-12,.9),('tbn',-24,.7)],'B4/1 B4/.75 B4/.75 C5/1.5 | C5/1 C5/.75 G4/2.25 | A4/1 A4/.75 A4/.75 C5/1.5 | B4/4 | B4/1 B4/.75 B4/.75 C5/1.5 | C5/2 A4/2 | B4/2 D5/2 | D#5/4 ',t0+32*q,.8,tr)
    refrain(T2,B*2)
    # face à face : presque rien. Un tambour de chaque côté
    crash(M,T3,.9,True);nappe(M,[('Em',8),('F',8),('Em',8),('B',8)],T3,.25,('vcl',));solo(M,[('shaku',0,1.)],'r/4 B4/1 C5/1 B4/2 | r/8 | E5/3 F5/1 E5/4 | r/8',T3,.6)
    for b in range(8):f(M,'gc',T3+4*b,.5+.06*b);b%2 and f(M,'taiko',T3+4*b+2,.5+.05*b);b>3 and f(M,'tak',T3+4*b+3,.4+.06*b)
    M.j('cuivres',I('tbn'),T3+8,[29,36],7,.5);M.j('cuivres',I('tbn'),T3+24,[35,42],7,.65);rouler(M,'perc','taiko',T4-8,T4,.1,1,.25);rouler(M,'perc','timb',T4-6,T4,.1,.9,.25,47);montee(M,T4,v=.95)
    up={'Em':'F#m','C':'D','Am':'Bm','B':'C#','F':'G','G':'A'};refrain(T4,[(up[c],d) for c,d in B*2],2,1.);orgue(M,[(up[c],d) for c,d in B*2],T4,.6)
    A2=[(up.get(c,'Em'),d) for c,d in A];pouls(T5,8,1,1);saturee(M,A2*2,T5,br,1);motif(M,'vlns','ostinato',A2*2,T5,[0,1,2,1,3,1,2,1],.25,66,.6,(1.2,.7,.9,.7));solo(M,[('violon',0,1.),('shaku',0,.9)],(kz+' ')*2,T5,.95,2);cuivres(M,A2*2,T5,.8)
    E=[('G',4),('A',4),('F#m',12)];cuivres(M,E,T6,1,tpt=True);nappe(M,E,T6,.8);[(crash(M,T6+t,1,t==8),f(M,'gc',T6+t,1),f(M,'taiko',T6+t,1)) for t in(0,4,8)];solo(M,[('shaku',0,1.)],'r/10 C#5/3 D5/1 C#5/6',T6,.6)
    return M,dict(orgue=-22,koto=-18,solo_shaku=-15.5,solo_violon=-17,solo_cor=-20,solo_tbn=-22,perc=-14),dict(basse=.06,koto=.25,perc=.3),espace(2.2)
# ------------------------------------------------------------------ 2. Pharos : la course vers le phare, 6/8 lumineux
def pharos():
    M=Morceau(396,96,22);A=[('Bm',12),('G',12),('D',12),('A',12)];B=[('G',6),('A',6),('Bm',6),('D/F#',6),('G',6),('A',6),('F#m',6),('Bm',6)];C_=[('Em',12),('Bm/D',12),('C',12),('F#',12)];u=12;T1,T2,T3,T4,T5,T6=48,144,240,336,384,528
    fh=[0,2,3,4,3,2,1,3,4,5,4,3];motif(M,'harpe','harpe',A,0,fh,1,47,.55,(1.15,.75,.9),d=6);motif(M,'pno','piano',A[2:],24,[4,None,None,5,None,None],1,66,.45,d=6);montee(M,T1,v=.5)
    def pas(t0,nb,v=.7,plein=0):
        coups(M,'cadre',t0,nb,12,((0,1),(4,.6),(6,.8),(10,.6)),v);coups(M,'tak',t0,nb,12,[(o,.25+.3*(o in(0,3,6,9))) for o in range(12)],v);coups(M,'grelot',t0,nb,12,((3,.4),(9,.4)),v)
        if plein:coups(M,'taiko',t0,nb,12,((0,1),(3,.5),(4,.6),(6,.85),(9,.6),(10,.7)),v);coups(M,'gc',t0,nb,12,((0,1),(6,.8)),v);coups(M,'cc',t0,nb,12,((3,.55),(9,.7)),v);[crash(M,t0+12*b,.75 if b%4==0 else .3,b%8==0) for b in range(nb)]
    m1='F#5/6 E5/3 D5/3 | B4/9 D5/3 | A5/6 G5/3 F#5/3 | E5/12 | F#5/6 G5/3 A5/3 | B5/6 A5/3 G5/3 | F#5/3 E5/3 D5/3 F#5/3 | E5/9 r/3'
    motif(M,'harpe','harpe',A*2,T1,fh,1,47,.5,(1.15,.75,.9),d=6);motif(M,'vcls','ostinato',A*2,T1,[0,1,2],1,47,.5,(1.2,.7,.8));pas(T1,8,.65);nappe(M,A*2,T1,.32,('alt','vcl'));solo(M,[('violon',0,1.),('flu',0,.6)],m1,T1,.8);rouler(M,'perc','taiko',T2-12,T2,.2,.95,1);montee(M,T2)
    m2='D5/3 G5/3 | A5/3 E5/3 | F#5/6 | D5/3 A5/3 | B5/3 A5/3 | C#6/3 A5/3 | A5/4 F#5/2 | F#5/6 | D5/3 G5/3 | A5/3 C#6/3 | D6/6 | A5/3 F#5/3 | G5/3 B5/3 | A5/3 E5/3 | F#5/3 C#5/3 | B4/6 '
    def refrain(t0,tr=0,v=.85,fort=0):
        ch=B*2;h=lambda c:c;pas(t0,8,.95,1);nappe(M,ch,t0,.72);cuivres(M,ch,t0,v,tpt=fort);motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,2,1],1,69,.6,(1.2,.75,.85));basses(M,[(c,d) for c,d in ch],t0,(0,3),.85,d=1.6)
        for q,(c,d) in enumerate(ch):
            for o in(0,2,3,5):M.j('basses',I('vcls'),t0+6*q+o,ton(acc(c)[1],38),.8,.8)
        solo(M,[('violon',0,1.),('tpt' if fort else 'cor',0 if fort else -12,.75),('flu',12 if not fort else 0,.45)],m2,t0,.95)
    refrain(T2);
    # au-dessus de l'eau
    crash(M,T3,.6,True);motif(M,'pno','piano',C_*2,T3,[0,2,3,4,3,2],1,50,.5,(1.1,.75,.85),d=6);aah(M,C_*2,T3,.45,'ooh');solo(M,[('htb',0,1.)],'B4/3 E5/6 G5/3 | F#5/9 E5/3 | E5/6 C5/3 G5/3 | F#5/12 | G5/3 B5/6 A5/3 | F#5/9 B5/3 | C6/6 B5/3 G5/3 | A#5/12',T3,.75);nappe(M,C_,T3+48,lambda t:.25+.4*(t-T3-48)/48);coups(M,'cadre',T3+48,4,12,((0,.8),(6,.6)));rouler(M,'perc','timb',T4-24,T4,.05,.9,1,54);montee(M,T4,v=.9)
    # deux mesures suspendues, puis tout
    f(M,'gc',T4,1);crash(M,T4,.9,True);motif(M,'harpe','harpe',A,T4,fh,1,47,.6,d=6);motif(M,'vlnt','cordes',A,T4,[4],12,66,.45,d=12);coups(M,'taiko',T4,4,12,((0,1),(6,.7),(9,.5),(10,.6),(11,.7)),lambda k:.5+.5*k);montee(M,T5,v=.9);rouler(M,'perc','cc',T5-12,T5,.1,.9,.5)
    refrain(T5,v=1.,fort=1);aah(M,B*2,T5,.6);orgue(M,B*2,T5,.45,False);refrain(T5+96,v=1.,fort=1)
    E=[('G',12),('A',12),('Bm',30)];nappe(M,E,T5+192,.75);cuivres(M,E,T5+192,.9);motif(M,'harpe','harpe',E,T5+192,fh,1,47,.6,d=6);solo(M,[('violon',0,1.)],'B5/9 A5/3 | C#6/12 | D6/3 C#6/3 B5/18',T5+192,.9);[(crash(M,T5+192+t,.9,t==24),f(M,'gc',T5+192+t,1)) for t in(0,12,24)]
    return M,dict(harpe=-18.5,piano=-20,solo_violon=-15,solo_flu=-21,solo_cor=-20,solo_tpt=-20,solo_htb=-16,nappe_v=-20,perc=-15.5),dict(harpe=.45,solo_violon=.5,solo_htb=.55,nappe_v=.6,perc=.35),espace(3.0)
# ------------------------------------------------------------------ 3. Rex : le Champion, valse d'acier et d'orgue
def rex():
    M=Morceau(132,125,23);A=[('Dm',3),('Bb',3),('Gm',3),('A',3),('Dm/F',3),('Eb',3),('Gm',3),('A',3)];B=[('Dm',3),('F',3),('C',3),('Gm',3),('Bb',3),('Dm',3),('Em7',3),('A',3)];C_=[('Bb',3),('C',3),('Am',3),('Dm',3),('Gm',3),('C',3),('F',3),('A',3)];T1,T2,T3,T4,T5,T6=24,72,120,168,192,240
    toc=lambda ch,t0,v=.7:motif(M,'org','orgue',ch,t0,[4,3,2,3,1,2,0,2,1,3,2,4],.25,69,v,(1.1,.85))
    orgue(M,A,0,.7);M.j('cloches',I('cloche'),0,[50,62],6,.8);[f(M,'gc',3*i,.5+.05*i) for i in range(8)];[M.j('cloches',I('cloche'),3*i,50,4,.5) for i in range(8)];rouler(M,'perc','timb',18,24,.1,.8,.25,45);montee(M,T1)
    def valse(t0,nb,v=.85,plein=0):
        coups(M,'gc',t0,nb,3,((0,1),),v);coups(M,'taiko',t0,nb,3,((0,1),(1,.45),(2,.6),(2.5,.4)),v);coups(M,'enc',t0,nb,6,((4,.45),),v)
        if plein:coups(M,'cc',t0,nb,3,((1,.5),(2,.7)),v);coups(M,'tak',t0,nb,3,[(o,.2+.15*(o%1==0)) for o in np.arange(0,3,.25)],v);[crash(M,t0+3*b,.75 if b%4==0 else .3,b%8==0) for b in range(nb)]
    def marcato(ch,t0,v=.8):
        t=t0
        for c,d in ch:
            r=acc(c)[1]
            for o,x in((0,1),(1,.65),(1.5,.6),(2,.8)):M.j('basses',I('cbs'),t+o,ton(r,28),.45,v*x);M.j('basses',I('vcls'),t+o,ton(r,38),.45,v*x)
            M.j('perc',I('timb'),t,ton(r,41),0,v);t+=d
    th='D4/2 F4/1 | A4/2 Bb4/1 | A4/1 G4/1 D4/1 | E4/3 | F4/2 A4/1 | Bb4/2 G4/1 | D5/1 C5/1 Bb4/1 | A4/3 '
    valse(T1,16,.8);marcato(A*2,T1);solo(M,[('tbn',0,1.),('cor',0,.9)],th*2,T1,.9);motif(M,'vcls','ostinato',A,T1+24,[0,1,2,3,2,1],.5,50,.55,(1.2,.75,.9));nappe(M,A,T1+24,.45,('vln','alt'));rouler(M,'perc','cc',T2-3,T2,.2,1,.25);montee(M,T2)
    mb='A5/2 F5/1 | C6/2 A5/1 | G5/1 E5/1 C5/1 | D5/3 | F5/2 Bb5/1 | A5/2 F5/1 | G5/1 A5/1 Bb5/1 | C#6/2 A5/1 '
    def refrain(ch,t0,v=.9,org=0):
        valse(t0,16,1,1);marcato(ch,t0,.9);cuivres(M,ch,t0,v,tpt=1);nappe(M,ch,t0,.7);motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,4,3,2,3,2,1,2,1],.25,67,.6,(1.2,.7,.85));solo(M,[('violon',0,1.),('tpt',0,.6)],mb*2,t0,.95);org and orgue(M,ch,t0,.75)
    refrain(B*2,T2)
    # l'orgue seul, la nef vide
    crash(M,T3,.9,True);toc(C_*2,T3,.6);solo(M,[('htb',0,1.),('violon',0,.7)],'D5/2 F5/1 | E5/2 G5/1 | C5/2 E5/1 | F5/2 D5/1 | Bb5/2 A5/1 | G5/2 E5/1 | A5/2 F5/1 | E5/3 | F5/2 Bb5/1 | G5/2 C6/1 | E5/2 A5/1 | D6/2 A5/1 | Bb5/1 A5/1 G5/1 | C6/1 Bb5/1 G5/1 | A5/3 | C#6/3',T3,.75);aah(M,C_,T3+24,.5);[f(M,'gc',T3+3*i,.3+.035*i) for i in range(16)];nappe(M,C_,T3+24,lambda t:.2+.5*(t-T3-24)/24);rouler(M,'perc','timb',T4-6,T4,.1,1,.25,45);montee(M,T4,v=.9)
    # il lève son épée : à l'unisson
    for i,(o,d) in enumerate(((0,3),(3,3),(6,3),(9,3),(12,3),(15,3),(18,3),(21,3))):
        r=[38,38,41,43,44,43,41,45][i]
        for q in(0,1,1.5,2):M.j('cuivres',I('tbns'),T4+o+q,[r,r+12],.4,.95);M.j('cuivres',I('cors'),T4+o+q,[r+12,r+24],.4,.9);M.j('basses',I('cbs'),T4+o+q,r-12 if r>40 else r,.4,.9);f(M,'taiko',T4+o+q,.9);f(M,'gc',T4+o+q,.8)
        crash(M,T4+o,.7,i%4==0);f(M,'enc',T4+o+2,.6)
    rouler(M,'perc','cc',T5-3,T5,.2,1,.125);montee(M,T5,v=1)
    refrain(B*2,T5,1.,1);aah(M,B*2,T5,.7);toc(B,T5+24,.55)
    E=[('Bb',3),('C',3),('Dm',12)];orgue(M,E,T6,.9);cuivres(M,E,T6,1,tpt=1);nappe(M,E,T6,.8);[(crash(M,T6+t,1,t==6),f(M,'gc',T6+t,1),f(M,'taiko',T6+t,1)) for t in(0,3,6)];M.j('cloches',I('cloche'),T6+6,[50,62,74],8,.9);rouler(M,'perc','timb',T6+6,T6+12,.4,1,.2,50)
    return M,dict(orgue=-17.5,solo_tbn=-16,solo_cor=-18,solo_violon=-16.5,solo_tpt=-20,solo_htb=-16.5,nappe_v=-19.5,cloches=-21),dict(orgue=.5,cloches=.7,perc=.4,nappe_v=.6),espace(3.8,.03)
# ------------------------------------------------------------------ 4. Vesper : le calme. Piano, harpe, un violon
def vesper():
    M=Morceau(69,132,24);A=[('Am',4),('F',4),('C',4),('G/B',4),('Am',4),('F',4),('Dm',4),('E',4)];B=[('F',4),('G',4),('Em',4),('Am',4),('F',4),('C/E',4),('Dm',4),('E',4)];T1,T2,T3=32,64,96
    motif(M,'pno','piano',A,0,[0,2,3,4,3,2,3,2],.5,45,.42,(1.15,.75,.85,.75),d=3);melodie(M,'pno','piano','r/4 | r/2 C5/1 D5/1 | E5/3 D5/1 | B4/4 | C5/2 E5/2 | A4/3 C5/1 | D5/2 F5/2 | E5/4',0,.55,lie=1.5)
    m='A4/2 C5/1 E5/1 | F5/3 E5/1 | G5/2 E5/1 C5/1 | D5/4 | E5/2 A5/1 G5/1 | F5/2 C5/2 | D5/1 E5/1 F5/1 D5/1 | E5/3 r/1';motif(M,'pno','piano',A,T1,[0,2,3,4,3,2,3,2],.5,45,.42,(1.15,.75,.85,.75),d=3);motif(M,'harpe','harpe',A,T1,[4,None,5,None],1,57,.4,d=4);solo(M,[('violon',0,1.)],m,T1,.62);nappe(M,A,T1,.2,('alt','vcl'))
    m2='A5/3 G5/1 | B5/3 G5/1 | G5/2 E5/1 B4/1 | C5/4 | F5/2 A5/2 | G5/3 E5/1 | F5/1 E5/1 D5/1 F5/1 | E5/2 G#5/2';motif(M,'harpe','harpe',B,T2,[0,2,3,4,5,4,3,2],.5,41,.5,(1.1,.8),d=3);nappe(M,B,T2,lambda t:.28+.2*np.sin((t-T2)/32*3.14));aah(M,B,T2,.32,'ooh');solo(M,[('violon',0,1.),('flu',0,.6)],m2,T2,.75);motif(M,'pno','piano',B,T2,[0,None,None,None],1,33,.4,d=4);[f(M,'gc',T2+4*i,.28) for i in range(8)]
    motif(M,'pno','piano',A,T3,[0,2,3,4,3,2,3,2],.5,45,.35,(1.15,.75,.85,.75),d=3);melodie(M,'violon','solo_violon','E5/6 r/2 | G5/3 E5/1 D5/4 | C5/6 r/2 | D5/2 B4/2 G#4/4',T3,.45,lie=.3);motif(M,'harpe','harpe',[('Am',14)],T3+32,[0,1,2,3,4,5,6,7,8,9],.5,45,.4,d=6);M.j('piano',I('pno'),T3+32,[33,45,52,57],8,.4)
    return M,dict(piano=-15.5,harpe=-19,solo_violon=-16,solo_flu=-21,cordes=-23,nappe_v=-24,perc=-26),dict(piano=.35,solo_violon=.6,harpe=.5),espace(3.6)
# ------------------------------------------------------------------ 5. Saltatio : danse à neuf temps, 2+2+2+3
def saltatio():
    M=Morceau(312,96,25);k9=9;A=[('D',9),('D',9),('Em',9),('A',9)];B=[('G',9),('D',9),('Em',9),('A',9),('G',9),('D/F#',9),('Em',9),('D',9)];C_=[('Bm',9),('F#m',9),('G',9),('A',9)];T1,T2,T3,T4,T5=18,18+72,18+216,18+288,18+432
    ac=(0,2,4,6);
    def danse(t0,nb,v=.8,plein=0):
        coups(M,'doum',t0,nb,9,((0,1),(4,.8),(6,.9)),v);coups(M,'tek',t0,nb,9,((2,.7),(5,.4),(7,.5),(8,.65)),v);coups(M,'tamb',t0,nb,9,((0,.5),(2,.6),(4,.6),(6,.7),(8,.4)),v);coups(M,'cadrem',t0,nb,9,[(o,.35) for o in range(9)],v)
        if plein:coups(M,'taiko',t0,nb,9,((0,1),(2,.5),(4,.7),(6,.9),(8,.6)),v);coups(M,'gc',t0,nb,9,((0,1),(6,.85)),v);coups(M,'grelot',t0,nb,9,((2,.5),(4,.5),(8,.5)),v);[crash(M,t0+9*b,.65 if b%4==0 else .25,b%8==0) for b in range(nb)]
    def pinces(ch,t0,v=.65):
        t=t0
        for c,_ in ch:
            r=acc(c)[1]
            for o in(0,4):M.j('basses',I('vcls'),t+o,ton(r,38),1.6,v*1.1)
            M.j('basses',I('vcls'),t+6,ton(r,38)+7,1.6,v);[M.j('basses',I('cbs'),t+o,ton(r,28),1.4,v) for o in(0,6)]
            for o,i in((0,0),(1,2),(2,1),(3,2),(4,3),(5,2),(6,1),(7,2),(8,3)):M.j('santur',I('santur'),t+o,arp(c,62,i),3,v*(1. if o in ac else .7));o in(2,5,8) and M.j('harpe',I('harpe'),t+o,arp(c,74,i%3),4,v*.6)
            t+=9
    [f(M,'doum',t,v) for t,v in((0,.9),(4,.7),(6,.8),(9,.9),(13,.7),(15,.9),(17,.7))];f(M,'tamb',8,.6)
    m1='D5/2 E5/2 F#5/2 A5/3 | F#5/2 E5/1 D5/1 E5/2 F#5/3 | G5/2 F#5/2 E5/2 B4/3 | C#5/2 D5/1 E5/1 C#5/2 A4/3 | D5/2 E5/2 F#5/2 A5/3 | B5/2 A5/2 F#5/2 D5/3 | E5/2 G5/2 F#5/1 E5/1 D5/3 | C#5/2 E5/2 A5/5 '
    danse(T1,8,.75);pinces(A*2,T1);solo(M,[('htb',0,1.),('flu',12,.45)],m1,T1,.85);rouler(M,'perc','cadre',T2-9,T2,.2,.9,1)
    m2='B5/2 A5/2 G5/2 D5/3 | A5/2 F#5/2 D5/2 F#5/3 | G5/2 F#5/1 E5/1 G5/2 B5/3 | A5/4 E5/5 | B5/2 A5/2 G5/2 B5/3 | A5/2 D6/2 A5/2 F#5/3 | G5/2 E5/2 F#5/2 E5/3 | D5/9 '
    def refrain(t0,v=.85,fort=0,tr=0):
        danse(t0,8,.95,1);pinces(B,t0,.75);nappe(M,B,t0,.55);solo(M,[('violon',0,1.),('htb',0,.7),('flu',12,.4)]+([('tpt',0,.6)] if fort else []),m2,t0,.95)
        t=t0
        for c,_ in B:
            r=ton(acc(c)[1],43)
            for o in ac:M.j('cuivres',I('cors'),t+o,[r+12,arp(c,r+13,0),arp(c,r+13,1)],1.1,v*(1 if o==0 else .75));fort and M.j('cuivres',I('tbns'),t+o,[r,r+7],1.1,v*.8)
            t+=9
    refrain(T2);refrain(T2+72,.95)
    # les tambours se répondent, les flûtes se moquent
    crash(M,T3,.6)
    for b in range(8):
        t=T3+9*b
        for o,x in((0,1),(1,.3),(2,.6),(3,.35),(4,.8),(5,.35),(6,1),(7,.5),(7.5,.4),(8,.7)):f(M,('doum','tek')[int(o)%2] if b%2==0 else 'cadre',t+o,x*(.6+.05*b));b>3 and f(M,'taiko',t+o,x*.6*(b/8))
        pinces([(C_*2)[b]],t,.5)
    solo(M,[('flu',0,1.)],'B5/1 A5/1 B5/2 F#5/2 B5/3 | r/9 | D6/1 C#6/1 D6/2 B5/2 G5/3 | r/9 | r/9 | A5/1 G#5/1 A5/2 F#5/2 C#5/3 | r/9 | E5/1 F#5/1 G5/1 A5/1 B5/1 C#6/1 D6/1 E6/2',T3,.85);solo(M,[('htb',0,1.)],'r/9 | A5/1 G5/1 F#5/2 C#5/2 A4/3 | r/9 | E5/1 D5/1 C#5/2 E5/2 A4/3 | B4/1 C#5/1 D5/2 F#5/2 B5/3 | r/9 | B5/1 A5/1 G5/2 D5/2 G4/3 | r/9',T3,.85);montee(M,T4,'montec')
    refrain(T4,.95,1);refrain(T4+72,1.,1);E=[('G',9),('A',9),('D',18)];nappe(M,E,T5,.6);danse(T5,2,1,1);cuivres(M,E,T5,.85,tpt=1);solo(M,[('violon',0,1.),('htb',0,.7)],'B5/2 A5/2 G5/2 B5/3 | C#6/2 B5/2 A5/2 E6/3 | D6/9',T5,.95);[(f(M,'gc',T5+18+t,1),f(M,'taiko',T5+18+t,1),crash(M,T5+18+t,.8)) for t in(0,)]
    return M,dict(santur=-18,harpe=-21,solo_htb=-15.5,solo_violon=-16,solo_flu=-19,solo_tpt=-20,perc=-14.5),dict(santur=.3,solo_htb=.4,perc=.3),espace(1.8)
# ------------------------------------------------------------------ 6. Umbrae : les ombres, cinq temps, piano grave et métal
def umbrae():
    M=Morceau(152,116,26);A=[('Cm',5),('Db',5),('Cm',5),('Gb',5)];B=[('Cm',5),('Ab',5),('Fm',5),('G',5),('Cm',5),('Db',5),('Bbm',5),('G',5)];T1,T2,T3,T4,T5=20,100,180,220,300
    pat=[(0,0),(.5,12),(1,0),(1.5,1),(2,12),(2.5,0),(3,6),(3.5,0),(4,11),(4.5,0)]
    def griffe(ch,t0,v=.7,oct=0):
        t=t0
        for c,_ in ch:
            r=ton(acc(c)[1],36)
            for o,i in pat:M.j('piano',I('pno'),t+o,[r+i]+([r+i+12] if oct else []),.45,v*(1.15 if o in(0,1.5,3) else .8))
            t+=5
    def machine(t0,nb,v=.8,plein=0):
        coups(M,'gc',t0,nb,5,((0,1),(1.5,.7),(3,.9)),v);coups(M,'frein',t0,nb,5,((2,.5),(4,.65)),v);coups(M,'tak',t0,nb,5,[(o,.16+.18*(o%1==.5)) for o in np.arange(0,5,.25 if plein else .5)],v)
        if plein:coups(M,'taiko',t0,nb,5,((0,1),(.75,.5),(1.5,.8),(3,.95),(3.75,.5),(4.5,.6)),v);coups(M,'cc',t0,nb,5,((2,.75),(4,.85)),v);coups(M,'enc',t0,nb,5,((3,.4),(4.5,.4)),v);[crash(M,t0+5*b,.75 if b%4==0 else .3,b%8==0) for b in range(nb)]
    griffe(A,0,.45);[f(M,'gc',5*i,.5) for i in range(4)];M.j('cordes',I('vlnt'),10,[72,73],10,.35);montee(M,T1,v=.5)
    griffe(A*4,T1,.62);machine(T1,16,.7);motif(M,'alts','ostinato',A*2,T1+40,[0,1,0,2,0,1,0,2,1,0],.5,60,.5,(1.2,.7));solo(M,[('cor',-12,1.),('tbn',-12,.7)],'r/20 | G4/3 Ab4/1 G4/1 | Db5/3 C5/2 | G4/2 Eb4/3 | Gb4/5 | C5/3 D5/1 Eb5/1 | Db5/3 Ab4/2 | G4/2 C5/3 | Bb4/2 Gb4/3 | G4/3 Ab4/1 G4/1 | F5/3 Db5/2 | Eb5/2 C5/3 | Db5/5 '.replace('r/20 |','r/20'),T1,.75)
    for i in range(8):M.j('cordes',I('vlnt'),T1+40+5*i,[72+i%3,73+i%3],4.8,.3+.03*i)
    rouler(M,'perc','cc',T2-5,T2,.1,1,.25);montee(M,T2)
    mb='G5/1.5 Eb5/.5 C5/1 D5/1 Eb5/1 | C6/3 Ab5/2 | Ab5/1.5 F5/.5 C5/1 F5/1 Ab5/1 | G5/3 B4/2 | G5/1.5 Eb5/.5 C5/1 G5/1 C6/1 | Db6/3 Ab5/2 | F5/1 Db5/1 Bb4/1 F5/2 | D5/2 G5/3 '
    def refrain(t0,v=.88,fort=0):
        ch=B*2;machine(t0,16,1,1);griffe(ch,t0,.75,1);cuivres(M,ch,t0,v,tpt=fort);nappe(M,ch,t0,.68);saturee(M,ch,t0,[(0,0,.6),(.75,0,.4),(1.5,0,.6),(3,1,.6),(3.75,0,.4),(4.5,-1,.4)],.75);motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,2,4,3,2,1,2],.5,67,.65,(1.25,.75));solo(M,[('violon',0,1.),('tpt' if fort else 'htb',0,.6)],mb*2,t0,.95)
    refrain(T2)
    # elles se cachent : souffle, griffures
    crash(M,T3,.8,True);aah(M,[('Cm',10),('Db',10),('Cm',10),('G',10)],T3,.35,'ooh');[f(M,'gc',T3+5*i,.4+.05*i) for i in range(8)];[M.j('piano',I('pno'),T3+a,m,.2,.55) for a,m in((2,96),(2.25,95),(7,92),(12,97),(12.25,96),(12.5,95),(17,90),(22,98),(22.25,97),(27,94),(27.25,95),(32,96),(32.25,97),(32.5,98),(32.75,99))];M.j('cordes',I('vlnt'),T3+20,[72,73,78],20,.4);rouler(M,'perc','timb',T4-10,T4,.05,1,.25,43);rouler(M,'perc','cc',T4-5,T4,.05,1,.125);montee(M,T4,v=1)
    refrain(T4,1.,1);orgue(M,B*2,T4,.6);griffe([('Cm',5)]*2,T5,.9,1);machine(T5,2,1,1);[f(M,'gc',T5+10,1),f(M,'taiko',T5+10,1),crash(M,T5+10,1,True)];M.j('piano',I('pno'),T5+10,[24,36,48],8,.9);M.j('cuivres',I('tbn'),T5+10,[36,43],7,.95)
    return M,dict(piano=-16.5,solo_cor=-17,solo_tbn=-20,solo_violon=-16,solo_htb=-20,solo_tpt=-20,nappe_v=-21,orgue=-22,perc=-13.5),dict(basse=.06,piano=.2,perc=.28),espace(2.0)
# ------------------------------------------------------------------ 7. Ira : la fureur, violon et orgue à pleine vitesse
def ira():
    M=Morceau(178,99,27);A=[('F#m',4),('D',4),('Bm',4),('C#',4)];B=[('F#m',4),('E',4),('D',4),('A/C#',4),('Bm',4),('F#m/A',4),('G',4),('C#',4)];T1,T2,T3,T4,T5,T6=16,80,144,176,208,272
    def galop(t0,nb,v=.9,plein=0):
        coups(M,'gc',t0,nb,4,[(o,1 if o%1==0 else .55) for o in np.arange(0,4,.5)],v*.8);coups(M,'taiko',t0,nb,4,((0,1),(.5,.4),(.75,.5),(1.5,.7),(2,.8),(2.75,.5),(3.5,.7)),v);coups(M,'tak',t0,nb,4,[(o,.15+.25*(o%1==.5)) for o in np.arange(0,4,.25)],v)
        if plein:coups(M,'cc',t0,nb,4,((1,.8),(3,.9)),v);[crash(M,t0+4*b,.8 if b%2==0 else .45,b%8==0) for b in range(nb)];coups(M,'enc',t0,nb,8,((6,.5),))
    def trilles(ch,t0,v=.7,fig=(4,3,2,3,1,2,0,2)):motif(M,'violon','solo_violon',ch,t0,list(fig),.25,69,v,(1.15,.85,.95,.85),d=.3)
    trilles(A,0,.7);[f(M,'gc',4*i,.8) for i in range(4)];rouler(M,'perc','cc',8,16,.05,1,.25);montee(M,T1)
    galop(T1,16,.75);trilles(A*2,T1,.65,(0,1,2,1,3,2,1,2));basses(M,A*4,T1,(0,.5,1,1.5,2,2.5,3,3.5),.75);nappe(M,A*4,T1,.35,('alt','vcl'));solo(M,[('cor',-12,1.),('tbn',-24,.7)],'F#5/3 E5/1 | F#5/2 A5/2 | B5/3 A5/1 | G#5/4 | F#5/3 E5/1 | D5/2 A5/2 | B5/2 D6/2 | C#6/4 ',T1+32,.9);montee(M,T2);rouler(M,'perc','timb',T2-4,T2,.3,1,.25,42)
    mb='C#6/1 A5/1 F#5/2 | B5/1 G#5/1 E5/2 | A5/1 F#5/1 D5/1 F#5/1 | E5/2 A5/2 | D6/1 B5/1 F#5/2 | C#6/2 A5/2 | B5/1 G5/1 D6/2 | C#6/2 F5/2 '
    def refrain(t0,v=.9,org=0):
        ch=B*2;galop(t0,16,1,1);basses(M,ch,t0,(0,.5,1,1.5,2,2.5,3,3.5),.85);cuivres(M,ch,t0,v,tpt=1);nappe(M,ch,t0,.75);motif(M,'vlns','ostinato',ch,t0,[0,2,1,2,3,2,1,2],.25,66,.62,(1.2,.7,.9,.7));solo(M,[('violon',0,1.),('tpt',0,.65)],mb*2,t0,1);org and (orgue(M,ch,t0,.85),aah(M,ch,t0,.6))
    refrain(T2)
    # l'orgue s'emballe
    crash(M,T3,1,True);motif(M,'org','orgue',A*2,T3,[4,3,2,1,3,2,1,0],.25,66,.75,(1.1,.85));[M.j('orgue',I('orgp'),T3+4*i,ton(acc((A*2)[i][0])[1],36),3.9,.8) for i in range(8)];coups(M,'taiko',T3,8,4,((0,1),(1.5,.6),(3,.8)),lambda k:.4+.6*k);montee(M,T4)
    galop(T4,8,.9,1);trilles(A*2,T4,.95,(7,6,5,4,6,5,4,3));cuivres(M,A*2,T4,.85);basses(M,A*2,T4,(0,1.5,3),.9);rouler(M,'perc','cc',T5-4,T5,.2,1,.125);montee(M,T5,v=1)
    refrain(T5,1.,1);E=[('D',4),('E',4),('F#m',12)];orgue(M,E,T6,.95);cuivres(M,E,T6,1,tpt=1);nappe(M,E,T6,.8);[(crash(M,T6+t,1,t==8),f(M,'gc',T6+t,1),f(M,'taiko',T6+t,1)) for t in(0,4,8)];trilles([('D',4),('E',4)],T6,.9,(0,1,2,3,4,5,6,7))
    return M,dict(solo_violon=-15.5,solo_cor=-18,solo_tbn=-21,solo_tpt=-19,orgue=-18.5,nappe_v=-21,perc=-14),dict(solo_violon=.35,perc=.28,orgue=.4),espace(2.4)
# ------------------------------------------------------------------ 8. Aurum : lent, immense
def aurum():
    M=Morceau(84,119,28);A=[('Gm',4),('Eb',4),('Bb',4),('F/A',4)];B=[('Gm',4),('Bb/F',4),('Eb',4),('Cm',4),('Gm',4),('F',4),('Eb',4),('D',4)];C_=[('Bb',4),('F/A',4),('Gm',4),('Eb',4),('Bb/D',4),('Eb',4),('Cm',4),('F',4)];T1,T2,T3,T4,T5=16,48,80,112,176
    aah(M,A,0,.4,'ooh');M.j('cloches',I('cloche'),0,[55,67],6,.6);M.j('cloches',I('cloche'),8,[58,70],6,.5);f(M,'gong',0,.6,p='cymb');motif(M,'santur','santur',A,0,[0,2,4,3],.5,67,.4,d=3)
    def lourd(t0,nb,v=.85,plein=0):
        coups(M,'gc',t0,nb,4,((0,1),(1.75,.6),(2,.9)),v);coups(M,'taiko',t0,nb,4,((0,1),(.75,.4),(1.75,.6),(2,.85),(3,.55),(3.5,.7),(3.75,.5)),v)
        if plein:coups(M,'cc',t0,nb,4,((1,.8),(3,.9)),v);coups(M,'tak',t0,nb,4,[(o,.18+.15*(o%.5==0)) for o in np.arange(0,4,.25)],v);[crash(M,t0+4*b,.85 if b%2==0 else .5,b%4==0) for b in range(nb)]
    lourd(T1,8,.7);nappe(M,B,T1,.45);motif(M,'vcls','ostinato',B,T1,[0,1,2,1,3,1,2,1],.25,43,.55,(1.2,.7,.9,.7));solo(M,[('cor',0,1.),('vcl',-12,.8)],'G4/2 A4/1 Bb4/1 | D5/3 C5/1 | Bb4/2 G4/2 | Eb4/2 G4/2 | D5/2 Eb5/1 D5/1 | C5/2 A4/2 | Bb4/2 G4/2 | A4/4',T1,.85);rouler(M,'perc','timb',T2-4,T2,.1,1,.25,50);montee(M,T2,v=.8)
    mc='F5/2 D5/1 F5/1 | A5/3 G5/1 | G5/1 F5/1 D5/2 | Eb5/3 G5/1 | F5/2 Bb5/2 | G5/3 Bb5/1 | C6/2 Bb5/1 G5/1 | A5/4 '
    def refrain(t0,v=.9,org=0,n_=1):
        ch=C_*n_;lourd(t0,8*n_,1,1);cuivres(M,ch,t0,v,tpt=1);nappe(M,ch,t0,.75);aah(M,ch,t0,.65);motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,4,3,2,1],.25,65,.55,(1.2,.75,.9,.75));basses(M,ch,t0,(0,.75,1.75,2,3,3.5),.85);solo(M,[('violon',0,1.),('tpt',0,.65)],mc*n_,t0,1);[M.j('cloches',I('cloche'),t0+4*i,ton(acc(ch[i][0])[1],58),4,.6) for i in range(8*n_)];org and orgue(M,ch,t0,.85)
    refrain(T2)
    crash(M,T3,.9,True);motif(M,'harpe','harpe',B,T3,[0,2,3,4,5,4,3,2],.25,43,.5,(1.1,.8),d=2);solo(M,[('violon',0,1.)],'Bb5/3 A5/1 | F5/4 | G5/2 Bb5/2 | Eb5/2 C5/2 | D5/3 Eb5/1 | F5/2 C5/2 | Bb4/1 C5/1 D5/1 G5/1 | F#5/4',T3,.75);nappe(M,B,T3,lambda t:.2+.4*(t-T3)/32,('alt','vcl'));[f(M,'gc',T3+4*i,.35+.06*i) for i in range(8)];rouler(M,'perc','cc',T4-4,T4,.05,1,.125);rouler(M,'perc','timb',T4-8,T4,.05,1,.25,53);montee(M,T4,v=1)
    refrain(T4,1.,1,2) if 0 else refrain(T4,1.,1);
    E=[('Eb',4),('F',4),('Gm',12)];T5=T4+32;orgue(M,E,T5,.95);cuivres(M,E,T5,1,tpt=1);nappe(M,E,T5,.85);aah(M,E,T5,.7);[(crash(M,T5+t,1,t==8),f(M,'gc',T5+t,1),f(M,'taiko',T5+t,1)) for t in(0,4,8)];M.j('cloches',I('cloche'),T5+8,[55,67],8,.9);solo(M,[('violon',0,1.),('tpt',0,.6)],'G5/2 Bb5/2 | A5/2 C6/2 | D6/8',T5,1);motif(M,'santur','santur',[('Gm',12)],T5+10,[0,2,4,3],.5,67,.4,d=3)
    return M,dict(santur=-20,harpe=-17.5,solo_cor=-16,solo_vcl=-18,solo_violon=-15.5,solo_tpt=-19,nappe_v=-18,cloches=-21,orgue=-18.5),dict(santur=.5,harpe=.45,cloches=.7,nappe_v=.6,perc=.42),espace(4.0,.03)
# ------------------------------------------------------------------ 9. Frater II : Brother, lourd, à mi-vitesse
def ferrum2():
    M=Morceau(102,127,29);A=[('Dm',4),('Dm',4),('Eb',4),('Dm',4)];B=[('Dm',4),('Bb',4),('Gm',4),('A',4)];T1,T2,T3,T4,T5=8,56,88,104,168;r1=[(0,0,.9),(1,0,.3),(1.5,0,.4),(2,3,.5),(2.75,1,.6),(3.5,0,.4)]
    def marteau(t0,nb,v=.9,plein=0):
        coups(M,'gc',t0,nb,4,((0,1),(.75,.5),(1.5,.7),(2.5,.6)),v);coups(M,'cc',t0,nb,4,((1,.9),(3,1)),v);coups(M,'frein',t0,nb,4,((1,.7),(3,.8),(3.75,.4)),v);coups(M,'enc',t0,nb,4,((2.5,.45),),v);coups(M,'tak',t0,nb,4,[(o,.14+.14*(o%.5==0)) for o in np.arange(0,4,.25)],v)
        if plein:coups(M,'taiko',t0,nb,4,((0,1),(.75,.6),(1.5,.8),(2.5,.7),(3.25,.5),(3.5,.6)),v);[crash(M,t0+4*b,.85 if b%2==0 else .5,b%8==0) for b in range(nb)]
    def bloc(ch,t0,v=.9,br=1):
        saturee(M,ch,t0,r1,v,bas=26);t=t0
        for c,_ in ch:
            r=ton(acc(c)[1],38)
            for o,x,l in r1:br and M.j('cuivres',I('tbns'),t+o,[r+x,r+x+7],l*.9,v);M.j('basses',I('cbs'),t+o,ton(acc(c)[1],28)+x,l,v*.8)
            t+=4
    [f(M,'frein',t,.5+.05*t) for t in range(8)];saturee(M,[('Dm',4)]*2,0,r1,.6,bas=26);montee(M,T1,'montec')
    marteau(T1,12,.85);bloc(A*3,T1,.85);motif(M,'vcls','ostinato',A*2,T1+16,[0,0,1,0,2,0,1,0],.25,50,.6,(1.2,.7));solo(M,[('tbn',0,1.),('cor',0,.8)],'r/16 A3/3 Bb3/1 | A3/2 D4/2 | G4/3 F4/1 | D4/4 | A3/3 Bb3/1 | D4/2 F4/2 | Bb4/2 G4/2 | A4/4 ',T1,.9);rouler(M,'perc','cc',T2-2,T2,.2,1,.125);montee(M,T2)
    def refrain(t0,nb,v=.95):
        ch=B*nb;marteau(t0,4*nb,1,1);bloc(ch,t0,.9,0);orgue(M,ch,t0,.8);cuivres(M,ch,t0,v,tpt=1);nappe(M,ch,t0,.75);motif(M,'vlns','ostinato',ch,t0,[3,2,1,2,0,1,2,1],.25,65,.62,(1.2,.7,.9,.7));solo(M,[('violon',0,1.),('cor',-12,.8)],'A5/1.5 G5/.5 F5/1 E5/1 | F5/3 D5/1 | Bb5/1.5 A5/.5 G5/1 D5/1 | E5/2 C#5/2 '*nb,t0,.95)
    refrain(T2,2)
    crash(M,T3,1,True);[f(M,'gc',T3+a,.55) for a in(0,.6,4,4.6,8,8.6,12,12.6)];motif(M,'pno','piano',[('Bb',4),('F/A',4),('Gm',4),('A',4)],T3,[4,None,5,3],.5,62,.45,d=2.5);nappe(M,[('Bb',4),('F/A',4),('Gm',4),('A',4)],T3,.25,('vln',),None);solo(M,[('flu',0,1.)],'D5/2 F5/1 E5/1 | C5/4 | Bb4/2 D5/2 | C#5/4',T3,.55);rouler(M,'perc','timb',T4-4,T4,.1,1,.125,50);montee(M,T4,v=1)
    marteau(T4,8,1,1);bloc(A*2,T4,1);motif(M,'org','orgue',A*2,T4,[2,1,0,1,3,1,0,1],.25,62,.6,(1.1,.85));refrain(T4+32,2,1.);T5=T4+64;bloc([('Dm',4)]*2,T5,1);marteau(T5,2,1,1);[f(M,'gc',T5+8,1),f(M,'taiko',T5+8,1),crash(M,T5+8,1,True)];M.j('cuivres',I('tbn'),T5+8,[38,45],6,1);M.j('orgue',I('orgp'),T5+8,38,6,.9)
    return M,dict(orgue=-19.5,perc=-13,cuivres=-17,solo_tbn=-17,solo_cor=-19,solo_violon=-17.5,solo_flu=-17,piano=-19),dict(basse=.05,perc=.24,orgue=.4,solo_flu=.6),espace(1.8)
# ------------------------------------------------------------------ 10. Kaze II : Red Kitsune, six temps, koto et cordes
def kaze2():
    M=Morceau(208,112,30);A=[('Bm',6),('G',6),('Em',6),('F#',6)];B=[('G',6),('A',6),('F#m',6),('Bm',6),('Em',6),('A',6),('D',6),('F#',6)];T1,T2,T3,T4,T5=24,96,192,240,336;fk=[0,2,4,3,5,4]
    motif(M,'koto','koto',A,0,fk,1,59,.65,(1.15,.75,.95),d=3);solo(M,[('shaku',0,1.)],'r/6 | F#5/4 E5/2 | r/3 B4/3 | C#5/6',0,.7);montee(M,T1,'montec',.5)
    def pas(t0,nb,v=.75,plein=0):
        coups(M,'taiko',t0,nb,6,((0,1),(2,.4),(3,.7),(5,.55)),v);coups(M,'tak',t0,nb,6,[(o,.2+.3*(o in(1,4))) for o in np.arange(0,6,.5 if plein else 1)],v);coups(M,'bord',t0,nb,6,((3,.6),),v)
        if plein:coups(M,'gc',t0,nb,6,((0,1),(3,.75)),v);coups(M,'cc',t0,nb,6,((3,.7),(5,.4)),v);[crash(M,t0+6*b,.7 if b%4==0 else .3,b%8==0) for b in range(nb)]
    m1='B4/3 C#5/1 D5/2 | F#5/4 D5/2 | E5/2 G5/2 B5/2 | A#5/3 F#5/3 | B5/3 A5/1 F#5/2 | D5/3 G5/3 | E5/1 F#5/1 G5/1 E5/3 | F#5/6 | D5/2 F#5/2 B5/2 | G5/4 F#5/2 | E5/2 B4/2 G5/2 | F#5/6 '
    motif(M,'koto','koto',A*3,T1,fk,1,59,.6,(1.15,.75,.95),d=3);pas(T1,12,.7);motif(M,'alts','ostinato',A*2,T1+24,[0,1,2,1,2,1],1,59,.45,(1.2,.75,.85));nappe(M,A*3,T1,.3,('alt','vcl'));solo(M,[('shaku',0,1.),('violon',0,.7)],m1,T1,.85)
    for i,(c,_) in enumerate(A*3):
        for o,x in((0,0),(2,12),(3,7),(5,12)):M.j('koto',I('sham'),T1+6*i+o,ton(acc(c)[1],52)+x,.9,.6)
    rouler(M,'perc','taiko',T2-6,T2,.2,1,.5);montee(M,T2)
    mb='B5/2 A5/1 G5/1 D5/2 | C#6/2 B5/1 A5/3 | A5/2 F#5/1 C#5/3 | D5/2 F#5/4 | G5/2 B5/2 E6/2 | C#6/4 A5/2 | F#5/2 A5/2 D6/2 | C#6/6 '
    def refrain(t0,v=.82,fort=0):
        ch=B*2;pas(t0,16,1,1);motif(M,'koto','koto',ch,t0,fk,1,59,.7,(1.15,.75,.95),d=3);cuivres(M,ch,t0,v);nappe(M,ch,t0,.7);motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,2,1,0,2,3,4,3,2],.5,66,.6,(1.2,.72,.9,.72));t=t0
        for c,_ in ch:
            for o in(0,2,3,5):M.j('basses',I('vcls'),t+o,ton(acc(c)[1],38),.9,.8);M.j('basses',I('cbs'),t+o,ton(acc(c)[1],28),.9,.75)
            t+=6
        solo(M,[('violon',0,1.),('shaku',-12 if not fort else 0,.9)],mb*2,t0,.95);fort and aah(M,ch,t0,.5)
    refrain(T2)
    # une lame qu'on range
    crash(M,T3,.5,True);motif(M,'koto','koto',A*2,T3,[0,None,2,None,3,None],1,59,.5,d=4);solo(M,[('shaku',0,1.)],'B5/4 A5/2 | G5/3 D5/3 | E5/6 | C#5/3 F#5/3 | B4/3 D5/3 | G5/6 | E5/2 F#5/2 G5/2 | A#5/6',T3,.65);nappe(M,A,T3+24,lambda t:.15+.45*(t-T3-24)/24);[f(M,'gc',T3+6*i,.3+.07*i) for i in range(8)];rouler(M,'perc','taiko',T4-12,T4,.1,1,.5);montee(M,T4,v=.9)
    refrain(T4,.95,1);E=[('G',6),('A',6),('Bm',18)];cuivres(M,E,T5,.9);nappe(M,E,T5,.75);[(crash(M,T5+t,.9,t==12),f(M,'gc',T5+t,1),f(M,'taiko',T5+t,1)) for t in(0,6,12)];[M.j('koto',I('koto'),T5+13+i*.5,m,4,.65) for i,m in enumerate((86,83,78,74,71,66,62,59,54,47))]
    return M,dict(koto=-16.5,solo_shaku=-16,solo_violon=-16.5,nappe_v=-21,perc=-15),dict(koto=.28,solo_shaku=.55),espace(2.3)
# ------------------------------------------------------------------ 11. Atash II : Rogue Cuman, le galop
def atash2():
    M=Morceau(164,111,31);A=[('Am',4),('Am',4),('Bb',4),('Am',4)];B=[('Dm',4),('Am',4),('Bb',4),('E',4),('Dm',4),('F',4),('G',4),('E',4)];T1,T2,T3,T4,T5=16,80,144,176,240
    trot=((0,1),(.5,.45),(.75,.6),(1,.85),(1.5,.45),(1.75,.6),(2,.95),(2.5,.45),(2.75,.6),(3,.85),(3.5,.5),(3.75,.65))
    coups(M,'cadre',0,4,4,trot,lambda k:.4+.5*k);M.j('cordes',I('cb'),0,[33],15,.5);M.j('cordes',I('vcl'),0,[45,52],15,.45);solo(M,[('cor',0,1.)],'r/4 A3/2 E4/2 | A4/6 G4/1 E4/1',0,.8);montee(M,T1)
    def galop(t0,nb,v=.8,plein=0):
        coups(M,'cadre',t0,nb,4,trot,v);coups(M,'doum',t0,nb,4,((0,1),(1.5,.6),(2,.9)),v);coups(M,'tek',t0,nb,4,((1,.7),(3,.75),(3.5,.4)),v);coups(M,'tamb',t0,nb,4,((1,.6),(3,.7)),v)
        if plein:coups(M,'taiko',t0,nb,4,((0,1),(.75,.5),(1,.7),(2,.9),(2.75,.5),(3,.8)),v);coups(M,'gc',t0,nb,4,((0,1),(2,.8)),v);coups(M,'enc',t0,nb,4,((3,.45),),v);[crash(M,t0+4*b,.75 if b%4==0 else .3,b%8==0) for b in range(nb)]
    def corde(ch,t0,v=.7):
        t=t0
        for c,_ in ch:
            r=ton(acc(c)[1],38)
            for o,x in((0,0),(.5,0),(.75,12),(1,7),(1.5,0),(1.75,12),(2,0),(2.5,0),(2.75,12),(3,7),(3.5,10),(3.75,12)):M.j('basses',I('vcls'),t+o,r+x,.3,v*(1.1 if o%1==0 else .75))
            for o,i in((0,0),(.5,1),(1,2),(1.5,3),(2,2),(2.5,1),(3,2),(3.5,0)):M.j('santur',I('santur'),t+o,arp(c,64,i),2,v*.6)
            t+=4
    m1='A4/1.5 Bb4/.5 C#5/1 D5/1 | E5/3 C#5/1 | D5/1 C#5/.5 Bb4/.5 G4/2 | A4/4 | E5/1.5 F5/.5 E5/1 D5/1 | C#5/2 A4/2 | Bb4/1 C#5/1 D5/1 F5/1 | E5/4 '
    galop(T1,16,.75);corde(A*4,T1,.7);solo(M,[('htb',0,1.),('violon',0,.65)],m1*2,T1,.85);nappe(M,A*2,T1+32,.35,('alt','vcl'),None);rouler(M,'perc','taiko',T2-4,T2,.2,1,.25);montee(M,T2)
    mb='A5/2 F5/1 A5/1 | E5/3 C#5/1 | D5/1 F5/1 Bb5/1 A5/1 | G#5/4 | A5/2 D6/2 | C6/2 A5/2 | B5/1 A5/1 G5/1 D5/1 | E5/2 G#5/2 '
    def refrain(t0,v=.9,fort=0):
        ch=B*2;galop(t0,16,1,1);corde(ch,t0,.8);cuivres(M,ch,t0,v,tpt=fort);nappe(M,ch,t0,.68);motif(M,'vlns','ostinato',ch,t0,[0,0,1,2,2,3],.5,69,.62,(1.2,.7,.85));solo(M,[('cor',-12,1.),('violon',0,.95)]+([('tpt',0,.7)] if fort else []),mb*2,t0,.95)
    refrain(T2)
    # il se moque
    crash(M,T3,.8,True)
    for b in range(8):
        t=T3+4*b;[f(M,'doum' if o%1==0 else 'ka',t+o,x*.8) for o,x in((0,1),(.75,.4),(1.5,.7),(2,.9),(2.75,.4),(3,.7),(3.5,.5))];M.j('basses',I('vcls'),t,33+12,1.5,.7);M.j('basses',I('vcls'),t+2,34+12,1.5,.6)
    solo(M,[('htb',0,1.)],'A5/.5 G#5/.5 A5/1 r/2 | E5/.5 D#5/.5 E5/1 r/2 | C#5/.5 D5/.5 E5/.5 F5/.5 E5/2 | r/4 | A5/.5 Bb5/.5 A5/1 r/2 | F5/.5 E5/.5 D5/1 r/2 | C#5/.5 D5/.5 F5/.5 G#5/.5 A5/2 | r/4',T3,.9);solo(M,[('tbn',-24,1.)],'r/2 A4/.5 G#4/.5 A4/1 | r/2 E4/.5 D#4/.5 E4/1 | r/4 | A4/1 Bb4/1 A4/2 | r/2 A4/.5 Bb4/.5 A4/1 | r/2 F4/.5 E4/.5 D4/1 | r/4 | E4/4',T3,.9);rouler(M,'perc','cc',T4-4,T4,.1,1,.125);montee(M,T4,v=.9)
    refrain(T4,1.,1);E=[('Dm',4),('E',4),('A',12)];cuivres(M,E,T5,1,tpt=1);nappe(M,E,T5,.8);[(crash(M,T5+t,1,t==8),f(M,'gc',T5+t,1),f(M,'taiko',T5+t,1)) for t in(0,4,8)];solo(M,[('cor',-12,1.),('violon',0,.8)],'F5/2 A5/2 | G#5/2 B5/2 | A5/7',T5,.95)
    return M,dict(santur=-19.5,solo_htb=-16,solo_violon=-17,solo_cor=-16.5,solo_tpt=-20,solo_tbn=-18,perc=-13.5),dict(santur=.3,perc=.3),espace(2.2)
N=dict(duellum=duellum,pharos=pharos,rex=rex,vesper=vesper,saltatio=saltatio,umbrae=umbrae,ira=ira,aurum=aurum,ferrum2=ferrum2,kaze2=kaze2,atash2=atash2)
if __name__=='__main__':
    for k in sys.argv[1:] or N:
        t=time.time();M,vol,rev,ir=N[k]();os.makedirs('nouveaux',exist_ok=True);y,D,lo=finir(M,vol,rev,ir,f'nouveaux/{k}.wav');q=np.sqrt((y[:len(y)//SR*SR].reshape(-1,SR,2)**2).mean((1,2)));print(k,round(len(y)/SR),'s, rendu',round(time.time()-t),'s','forme',' '.join(f'{20*np.log10(x+1e-6):.0f}' for x in q[::6]),{a:float(b) for a,b in D.items()},flush=True)
