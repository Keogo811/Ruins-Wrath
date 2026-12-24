import sys
from compo import *
def f(M,k,t,v=.8,mi=None,p='perc'):M.j(p,I(k),t,mi,0,v,hum=.004)
def montee(M,t,k='monte',v=.7):
    x=I(k).N[0][0];pk=np.argmax(np.abs(x).max(1))/SR;M.j('cymb',I(k),t-pk/M.b,None,0,v,hum=0)
def crash(M,t,v=.8,g=False):f(M,'crash',t,v,p='cymb');g and f(M,'gong',t,v*.8,p='cymb')
def motif(M,k,piste,ch,t0,fig,pas,bas,v=.65,acc_=(1,),oct2=False,d=None):
    """Ostinato : fig = degrés d'arpège (None = silence), répété sur chaque accord."""
    t=t0;q=0
    for c,L in ch:
        for i in range(int(round(L/pas))):
            a=fig[i%len(fig)]
            if a is not None:
                m=arp(c,bas,a);vv=(v(t) if callable(v) else v)*acc_[i%len(acc_)];M.j(piste,I(k),t+i*pas,m if not oct2 else [m,m+12],(d or pas*.95),vv)
        t+=L
def basses(M,ch,t0,ryt,v=.8,ks=('cbs','vcls'),bas=(28,40),piste='basses',d=.45):
    t=t0
    for c,L in ch:
        b=acc(c)[1]
        for i in range(int(L//4 if L>=4 else 1)):
            for o in ryt:
                if o<L:
                    for k,z in zip(ks,bas):M.j(piste,I(k),t+i*4+o,ton(b,z),d,v)
        t+=L
def melodie(M,k,piste,mel,t0,v=.7,tr=0,lie=.08):
    t=t0
    for m in mel.split():
        if m=='|':continue
        a,d=m.split('/');d=float(eval(d))
        if a!='r':M.j(piste,I(k),t,n(a)+tr,d+lie,v)
        t+=d
    return t
# ------------------------------------------------------------------ 1. combat général, latin brisé
def sanguis():
    M=Morceau(152,111,1);A=[('Dm',8),('Bb',8),('F',8),('C',8)];B=[('Dm',4),('Bb',4),('F',4),('C/E',4),('Gm',4),('Dm/F',4),('Bb',4),('A',4)]
    fig=[0,2,1,2,3,2,1,2];T0,TA,TB,TC,TD,TE=0,32,96,160,192,256
    # introduction : ostinato grave qui monte
    intro=[('Dm',8),('Bb',8),('Gm',8),('A',8)];cre=lambda t:.35+.4*(t/32)
    motif(M,'vcls','ostinato',intro,0,fig,.5,50,cre,(1.2,.8,.9,.8));motif(M,'alts','ostinato',intro[2:],16,fig,.5,62,.55,(1.2,.8,.9,.8));nappe(M,intro,0,cre,('vcl',),'cb')
    for t in(0,8,16,24,28,30,31):f(M,'gc',t,.55+.3*t/32);f(M,'taiko',t,.5+.4*t/32)
    rouler(M,'perc','timb',24,32,.15,.8,.25,45);montee(M,32)
    # couplet : voix seule
    mA='A4/3 D5/1 F5/2 E5/1 D5/1 | D5/3 C5/1 Bb4/2 C5/1 D5/1 | C5/3 A4/1 F4/1 A4/1 C5/1 F5/1 | E5/3 D5/1 C5/2 E5/2'
    mA2='A4/3 D5/1 F5/2 E5/1 D5/1 | G5/3 F5/1 D5/2 E5/1 F5/1 | E5/1 F5/1 C5/2 A4/1 C5/1 F5/2 | E5/3 F5/1 E5/3 r/1'
    tx='san gwis la pis ru i na me a fe rum in ven tis luks a ma ra no ʧi teː san gwis la pis'.replace('teː','te')
    tx2='o ɡla di us ke de ro na ven to de os in ne ɡro la kri me sol u na'
    L1,t,_,_=chant(mA,tx,TA);L2,t,_,_=chant(mA2,tx2,t);crash(M,TA,.7)
    A2=A[:3]+[('C',4),('A',4)]
    motif(M,'vcls','ostinato',A+A2,TA,fig,.5,50,.6,(1.2,.75,.9,.75));motif(M,'alts','ostinato',A+A2,TA,fig[::-1],.5,62,.45,(1.2,.75,.9,.75));nappe(M,A+A2,TA,.35,('alt','vcl'));basses(M,A+A2,TA,(0,1.5,3),.7)
    for b in range(16):
        t=TA+4*b;f(M,'taiko',t,.8);f(M,'taiko',t+1.5,.55);f(M,'taiko',t+3,.6);f(M,'tak',t+2,.5)
        if b>=8:
            for o in(.5,1,2.5,3.5):f(M,'tak',t+o,.3+.05*(b%4))
    melodie(M,'cor','cuivres','r/32 D4/6 C4/2 Bb3/6 D4/2 C4/6 F4/2 E4/4 C#4/4',TA,.5);rouler(M,'perc','cc',TB-4,TB,.15,.8,.25);montee(M,TB)
    # refrain : choeur
    ry=lambda q,d:[(0,1.4),(1.5,.45),(2,.95),(3,.95)] if q%2==0 else [(0,2.4),(2.5,.45),(3,.95)]
    tc='i ra i ra | ʧe li ka | la pi de sur | ɡunt e ter | i ra i ra | iɡ nis me | no men de le | re de o'
    haut=[69,70,72,72,74,74,77,76];C1,_=voix4(B*2,ry,tc,TB,.85,haut*2)
    def refrain(t0,ch,tr=0,fort=.85):
        motif(M,'vlns','ostinato',ch,t0,[0,1,2,3,2,1,3,2],.5,69+tr,.7,(1.25,.75,.9,.8));motif(M,'alts','ostinato',ch,t0,fig,.5,62,.6,(1.2,.75,.9,.75));nappe(M,ch,t0,.65);basses(M,ch,t0,(0,.5,1.5,2,3,3.5),.85);t=t0
        S=satb([c for c,_ in ch],None,((62,77),(55,70),(48,62),(34,46)))
        for (c,d),(s,a,te,b) in zip(ch,S):
            M.j('cuivres',I('tbn'),t,[te,b+12 if b<40 else b],d-.1,fort);M.j('cuivres',I('cor'),t,[s,a],d-.1,fort*.9);M.j('cuivres',I('tub'),t,[b],d-.1,fort*.8)
            for o in(0,1.5,3):M.j('cuivres',I('tbns'),t+o,[te,b+12 if b<40 else b],.4,fort)
            t+=d
        for b in range(int(duree(ch)/4)):
            t=t0+4*b;crash(M,t,.75 if b%4==0 else .45,b%8==0)
            for o,v in((0,1),(.75,.6),(1.5,.85),(2.5,.7),(3,.9)):f(M,'taiko',t+o,v*.95);
            for o in(0,1.5,3):f(M,'gc',t+o,.8)
            for o in np.arange(0,4,.5):f(M,'tak',t+o,.35+.3*(o in(1,3)))
            for o in(1,3):f(M,'cc',t+o,.6)
            M.j('perc',I('timb'),t,ton(acc(ch[b%len(ch)][0])[1],41),0,.8)
    refrain(TB,B*2)
    # respiration : piano, voix seule
    Cc=[('Bb',8),('F/A',8),('Gm',8),('A',8)];motif(M,'pno','piano',Cc,TC,[0,2,4,5,4,2,3,2],.5,46,.5,(1.1,.8,.9,.8),d=2);nappe(M,Cc,TC,.3,('vln','alt'),None);f(M,'gc',TC,.8);f(M,'gong',TC,.5,p='cymb')
    mC='F5/3 E5/1 D5/4 | C5/3 D5/1 A4/4 | Bb4/2 D5/2 G5/3 F5/1 | E5/6 r/2';L3,t,_,_=chant(mC,'lu na lu na per di ta so ror ne ɡra ʃi me',TC,.7)
    rouler(M,'perc','timb',TC+24,TD,.1,.9,.25,45);rouler(M,'perc','cc',TC+28,TD,.1,.9,.25);montee(M,TD,v=.9)
    # dernier refrain, un ton plus haut, avec la soliste au-dessus
    up={'Dm':'Em','Bb':'C','F':'G','C/E':'D/F#','Gm':'Am','Dm/F':'Em/G','A':'B'};B2=[(up[c],d) for c,d in B];C2,_=voix4(B2*2,ry,tc,TD,.95,[h+2 for h in haut]*2);refrain(TD,B2*2,2,.95);orgue(M,B2*2,TD,.55)
    mD='B4/1 E5/1 G5/2 | E5/3 D5/1 | D5/2 G5/2 | F#5/4 | E5/1 A5/1 G5/2 | E5/3 G5/1 | G5/2 E5/2 | F#5/4 '*2;L4,t,_,_=chant(mD,'i ra san gwis me a de i sur ɡe ter ra me i na ʧe li no ka',TD,.8)
    E=[('Em',4),('C',4),('Am',4),('B',4),('Em',12)];nappe(M,E,TE,.75);orgue(M,E,TE,.6);C3,_=voix4(E,lambda q,d:[(0,d-.3)],'i ra ʧe li aː',TE,.9);
    for t in(0,4,8,12,16):crash(M,TE+t,.8,t==16);f(M,'gc',TE+t,1);f(M,'taiko',TE+t,1)
    rouler(M,'perc','timb',TE+8,TE+16,.3,1,.25,47)
    poser_choeur(M,[a+b+c for a,b,c in zip(C1,C2,C3)]);poser_solo(M,L1+L2+L3+L4)
    return M,dict(orgue=-22),dict(solo=.42,choeur=.55,perc=.35),espace(2.3)
# ------------------------------------------------------------------ 2. géants : orgue, grec brisé
def colossos():
    M=Morceau(88,144,2);P=[('Cm',3),('Ab',3),('Fm',3),('G',3),('Cm/Eb',3),('Ab',3),('Db',3),('G',3)];R=[('Cm',3),('Bb',3),('Ab',3),('Eb/G',3),('Fm',3),('Cm/Eb',3),('Db',3),('G',3)];T1,T2,T3,T4,T5=24,72,120,144,192
    def toccata(ch,t0,v=.75,bas=72):motif(M,'org','orgue',ch,t0,[3,2,1,2,0,2,4,2,1,2,3,2],.25,bas,v*.8,(1.1,.9));
    # l'orgue seul, puis la pédale
    toccata(P,0);t=0
    for i,(c,d) in enumerate(P):
        if i>=2:M.j('orgue',I('orgp'),t,ton(acc(c)[1],36),d-.03,.85,hum=0)
        t+=d
    f(M,'gong',0,.7,p='cymb');montee(M,T1);rouler(M,'perc','timb',18,24,.1,.7,.25,43)
    # entrée du choeur, presque a cappella
    tg='ky ri e ko los | si ðe os | me li θos'
    hy=lambda q,d:[(0,1.45),(1.5,.45),(2,.95)] if q%2==0 else [(0,2.8)]
    tg='ko lo si θa na | tos li θon | e le i son | ni ma pi ros | u ra ne | ðe os | si ɡa'.replace('ni ma','mni ma').replace('mni','mi')
    H=[67,68,68,67,72,72,73,71];C1,_=voix4(P*2,hy,tg,T1,.72,H*2);orgue(M,P*2,T1,.45,False);
    for b in range(16):f(M,'gc',T1+3*b,.45+.02*b);b>=8 and f(M,'taiko',T1+3*b+2,.4+.03*(b-8));b>=8 and f(M,'taiko',T1+3*b+1,.35+.03*(b-8))
    nappe(M,P,T1+24,lambda t:.35+.35*(t-T1-24)/24);motif(M,'vlnt','cordes',P,T1+24,[3],3,67,.4,d=3);montee(M,T2);rouler(M,'perc','timb',T2-6,T2,.15,.95,.25,43)
    # la marche des géants
    def marche(ch,t0,v=.9):
        t=t0;S=satb([c for c,_ in ch],None,((60,76),(55,70),(46,60),(33,45)))
        for i,((c,d),(s,a,te,b)) in enumerate(zip(ch,S)):
            M.j('cuivres',I('tbn'),t,[te,b+12],d-.1,v);M.j('cuivres',I('tub'),t,[b],d-.1,v);M.j('cuivres',I('cor'),t,[s,a],d-.1,v*.9);M.j('perc',I('timb'),t,ton(b,41),0,.95);crash(M,t,.75 if i%4==0 else .4,i%4==0)
            f(M,'gc',t,1);f(M,'taiko',t,1);f(M,'taiko',t+1,.55);f(M,'taiko',t+1.5,.75);f(M,'taiko',t+2,.85);f(M,'taiko',t+2.5,.6);f(M,'frein',t+2,.35)
            for o in(.75,1.25,1.75,2.25,2.75):f(M,'tak',t+o,.35)
            for o in(0,.5,1,1.5,2,2.5):M.j('basses',I('vcls'),t+o,ton(b,38),.4,.85 if o in(0,1.5) else .6);M.j('basses',I('cbs'),t+o,ton(b,28),.4,.8)
            t+=d
    marche(R*2,T2);orgue(M,R*2,T2,.7);H2=[72,74,72,70,72,75,73,71];C2,_=voix4(R*2,hy,'ðe os ko los | se ra | ɣi ɣan tos me | mi | li θi ni psi | xe na | ka te ra | pi ros'.replace('ɣ','g'),T2,.95,H2*2);motif(M,'vlns','ostinato',R*2,T2,[2,1,0,1,3,1,4,3,2,3,1,2],.25,67,.62,(1.2,.75,.85));nappe(M,R*2,T2,.6)
    # silence, soliste et orgue doux
    S_=[('Ab',3),('Eb/G',3),('Fm',3),('Cm',3),('Db',3),('Ab/C',3),('Fm',3),('G',3)];orgue(M,S_,T3,.4,False);f(M,'gc',T3,.9);f(M,'gong',T3,.6,p='cymb')
    L1,_,_,_=chant('Eb5/2 C5/1 Bb4/3 | Ab4/1 C5/1 F5/1 Eb5/3 | F5/2 Eb5/1 C5/3 | C5/1 Bb4/1 Ab4/1 B4/3','mi te ra li θi ni ma ti a ni ʃo ma pi ro na',T3,.8);montee(M,T4,v=.9);rouler(M,'perc','timb',T4-6,T4,.1,1,.25,43);rouler(M,'perc','taiko',T4-3,T4,.2,.9,.25)
    # tout ensemble : toccata, choeur, marche
    marche(R*2,T4,1);toccata(R*2,T4,.8);orgue(M,R*2,T4,.8);C3,_=voix4(R*2,hy,'ðe os ko los | se ra | ɡi ɡan tos me | mi | li θi ni psi | xe na | ka te ra | pi ros',T4,1,H2*2);nappe(M,R*2,T4,.8)
    L2,_,_,_=chant('G5/3 F5/3 Eb5/2 F5/1 G5/3 Ab5/2 G5/1 G5/3 F5/3 D5/3 '*2,'a ni ma ðe os xe na mi ra lo',T4,.75)
    E=[('Fm',3),('Cm/G',3),('G7',3),('C',9)];orgue(M,E,T5,.9);nappe(M,E,T5,.8);C4,_=voix4(E,lambda q,d:[(0,d-.2)],'ki ri e son',T5,1,[72,72,71,72]);marche(E[:3],T5,1);crash(M,T5+9,1,True);f(M,'gc',T5+9,1);rouler(M,'perc','timb',T5+9,T5+15,.5,1,.2,48);M.j('cuivres',I('cor'),T5+9,[64,67],8,.9);M.j('cuivres',I('tbn'),T5+9,[48,55],8,.9);M.j('cloches',I('cloche'),T5+9,[60,72],6,.8)
    for i in range(16):M.j('cloches',I('cloche'),T4+3*i,ton(acc((R*2)[i][0])[1],60),3,.5)
    poser_choeur(M,[a+b+c+d for a,b,c,d in zip(C1,C2,C3,C4)],nb=4);poser_solo(M,L1+L2,voix='af_heart+jf_alpha',plafond=360)
    return M,dict(orgue=-16.5,perc=-14),dict(solo=.6,choeur=.75,orgue=.5,perc=.4,cloches=.7),espace(4.2,.03)
# ------------------------------------------------------------------ 3. Red Kitsune, japonais brisé
def kitsune():
    M=Morceau(168,124,3);A=[('Em',8),('C',8),('Am',8),('B7',8)];B=[('C',4),('D',4),('Bm',4),('Em',4),('Am',4),('D/F#',4),('G',4),('B',4)];T1,T2,T3,T4,T5,T6=32,96,160,224,256,320
    melodie(M,'shaku','flute','B4/3 C5/1 B4/4 | r/1 E5/2 F#5/1 G5/3 F#5/1 | E5/2 C5/2 B4/4 | r/2 F#4/1 G4/1 B4/6',0,.75,lie=.15);nappe(M,[('Em',16),('C',8),('B',8)],0,.25,('alt','vcl'))
    gam=[64,66,67,71,72,76,78,79,83]
    for t,i in((3.5,0),(4,3),(4.5,4),(5,5),(12,8),(12.25,7),(12.5,6),(12.75,5),(13,4),(13.25,3),(20,3),(20.5,2),(21,1),(21.5,0),(28,0),(28.25,1),(28.5,2),(28.75,3),(29,4),(29.25,5),(29.5,6),(29.75,7),(30,8)):M.j('koto',I('koto'),t,gam[i],2,.6)
    rouler(M,'perc','taiko',24,32,.15,.9,.5);montee(M,32,'montec')
    fk=[0,3,5,3,4,3,5,7];rk=[1.2,.7,.95,.7,1,.7,.95,.8]
    def groove(ch,t0,v=.7,plein=False):
        t=t0
        for c,L in ch:
            r=acc(c)[1]
            for i in range(int(L*2)):
                M.j('koto',I('koto'),t+i*.5,arp(c,64,[0,2,1,3,2,1,4,2][i%8]),1.,v*.75*rk[i%8])
                if i%8 in(0,3,6):M.j('koto',I('sham'),t+i*.5,[ton(r,52)],.6,v);M.j('koto',I('sham'),t+i*.5+.25,[ton(r,64)],.4,v*.5)
            t+=L
        for b in range(int(duree(ch)/4)):
            t=t0+4*b
            for o,vv in((0,1),(1.5,.7),(2.5,.6),(3,.85)):f(M,'taiko',t+o,vv*v*1.2)
            for o in(.5,1,2,3.5):f(M,'tak',t+o,.4*v*1.3)
            f(M,'bord',t+2,.6);
            if plein:
                for o in(0,1.5,3):f(M,'gc',t+o,.8)
                for o in np.arange(0,4,.25):f(M,'tak',t+o,.18+.14*(o%1==.5))
                crash(M,t,.7 if b%4==0 else .3)
    A2=A[:3]+[('B7',4),('B',4)]
    groove(A+A2,T1,.62);basses(M,A+A2,T1,(0,1.5,3),.65);nappe(M,A+A2,T1,.33,('alt','vcl'));motif(M,'vcls','ostinato',A2,T1+32,[0,1,2,1],.5,52,.5,(1.2,.8))
    L1,t,_,_=chant('E5/2 B4/1 C5/1 B4/3 r/1 | G4/1 B4/1 C5/2 E5/3 r/1 | E5/2 F#5/1 G5/1 E5/2 C5/2 | B4/3 C5/1 B4/3 r/1 | E5/2 F#5/1 G5/1 B4/3 r/1 | C5/1 E5/1 G5/2 F#5/2 E5/2 | A5/2 G5/1 E5/1 C5/2 E5/2 | F#5/3 G5/1 F#5/3 r/1',
      'ʃi ro no ka ze a ka i ha na ki ta to mo ʃi ʦu me ru ju ki na mi ko e ha ɡa ne ʦu ki no ju me ra wa'.replace('j','j'),T1,.85)
    rouler(M,'perc','taiko',T2-4,T2,.3,1,.25);montee(M,T2)
    def refrain(t0,ch,tr=0):
        groove(ch,t0,.75,True);basses(M,ch,t0,(0,.5,1.5,2,3,3.5),.8);nappe(M,ch,t0,.65);motif(M,'vlns','ostinato',ch,t0,[0,2,1,3,2,4,3,1],.5,67,.65,(1.2,.75,.9,.8));S=satb([c for c,_ in ch],None,((62,76),(55,70),(48,62),(36,48)));t=t0
        for (c,d),(s,a,te,b) in zip(ch,S):M.j('cuivres',I('cor'),t,[s,a],d-.1,.75);M.j('cuivres',I('tbn'),t,[te,b],d-.1,.7);t+=d
    refrain(T2,B*2);mB='G5/2 E5/1 D5/1 | F#5/2 D5/1 A4/1 | F#5/1 G5/1 F#5/1 D5/1 | E5/3 r/1 | E5/1 G5/1 A5/2 | F#5/2 A5/1 F#5/1 | G5/2 D5/1 G5/1 | F#5/3 r/1 | G5/2 E5/1 D5/1 | F#5/2 A5/1 F#5/1 | F#5/1 G5/1 F#5/1 D5/1 | E5/3 r/1 | A5/2 G5/1 E5/1 | F#5/2 D5/2 | G5/1 A5/1 G5/1 F#5/1 | D#5/3 r/1'
    tb='ka e re no so ra | ki ʦu ne ja mi jo | ʃi zu ka na hi | ja i ba ma i te | na mi da no ko | ha ne to ru ka | mi mo re na i | ho no o ja'
    L2,t,_,_=chant(mB,tb,T2,.95);ch_=lambda q,d:[(0,1.9),(2,1.8)] if q%2==0 else [(0,3.7)];C1,_=voix4(B*2,ch_,'ka mi ja | ka ze no | ʃi ro ha',T2,.75)
    # duel : tambours et cordes pincées
    D=[('Em',4),('F',4),('Em',4),('F#dim',4),('Em',4),('F',4),('C',4),('B',4)]*2;crash(M,T3,.9,True)
    for b,(c,_) in enumerate(D):
        t=T3+4*b;g=.55+.4*b/16
        for o,v in((0,1),(.5,.4),(.75,.55),(1.5,.8),(2,.4),(2.25,.55),(3,.9),(3.5,.6)):f(M,'taiko',t+o,v*g*1.1)
        for o in np.arange(0,4,.25):f(M,'tak',t+o,(.2+.35*((o*4)%3==0))*g)
        r=ton(acc(c)[1],52)
        for o,i in((0,0),(.25,12),(.5,0),(.75,7),(1,12),(1.5,0),(1.75,12),(2.25,7),(2.5,12),(3,13 if b%2==0 else 11),(3.25,12),(3.5,7)):M.j('koto',I('sham'),t+o,r+i,.4,.8*g+.1)
        if b>=8:motif(M,'vcls','ostinato',[(c,4)],t,[0,0,1,0,2,0,1,0],.5,40,.8,(1.2,.8));f(M,'gc',t,.9);M.j('koto',I('tranh'),t,[r+12,r+19],2,.7)
        if b in(3,7,11):L2+=chant('B4/.5 C5/.5 B4/1','ha ja te',t+2,1)[0]
    # murmure
    W=[('C',8),('G/B',8),('Am',8),('B',8)];motif(M,'pno','piano',W,T4,[0,2,3,4,5,4,3,2],.5,48,.45,d=2);nappe(M,W,T4,.3,('vln','alt'),None);crash(M,T4,.6,True);f(M,'gc',T4,.9);L3,_,_,_=chant('G5/4 E5/2 D5/2 | D5/4 B4/3 r/1 | C5/2 E5/2 A5/3 G5/1 | F#5/6 r/2','ʃi zu ka ni ʦu ki na ku ju ki so ra',T4,.7);melodie(M,'violon','flute','r/16 E5/4 C5/4 B4/8',T4,.6)
    rouler(M,'perc','taiko',T5-8,T5,.1,1,.25);montee(M,T5,v=.9)
    refrain(T5,B*2);L4,_,_,_=chant(mB,tb,T5,1);C2,_=voix4(B*2,lambda q,d:[(0,.95),(1,.95),(2,1.9)],'ka mi ja | ʃi ro i | ka ze no | ho no o',T5,.95);motif(M,'vlnt','cordes',B*2,T5,[2],4,79,.5,d=4)
    E=[('C',4),('D',4),('Em',12)];nappe(M,E,T6,.7);C3,_=voix4(E,lambda q,d:[(0,d-.3)],'ka ze no',T6,.9)
    for t in(0,4,8):crash(M,T6+t,.9,t==8);f(M,'gc',T6+t,1);f(M,'taiko',T6+t,1)
    for i,m in enumerate(gam[::-1]):M.j('koto',I('koto'),T6+8+i*.25,m,3,.65)
    M.j('koto',I('koto'),T6+12,[40,52,64],6,.7);melodie(M,'shaku','flute','B4/2 C5/1 B4/5',T6+12,.6)
    poser_choeur(M,[a+b+c for a,b,c in zip(C1,C2,C3)],niv=(.8,.9,.9,1));poser_solo(M,L1+L2+L3+L4,double=.45)
    return M,dict(choeur=-18.5,koto=-17),dict(solo=.42,flute=.6,choeur=.55,koto=.25),espace(2.1)
# ------------------------------------------------------------------ 4. Rogue Cuman, persan brisé, 7/8
def atash():
    M=Morceau(312,107,4);b7=7;T0=28;G=8*b7;T1=T0+G;T2=T1+16*b7;T3=T2+16*b7;T4=T3+8*b7;T5=T4+24*b7
    for t in(0,14):
        for k,m in(('cb',38),('vcl',50),('vcl',57)):M.j('cordes',I(k),t,m,14.5,.45)
    M.j('orgue',I('orgqp'),0,38,T0,.5);f(M,'gong',0,.6,p='cymb');L0,_,_,_=chant('A4/5 Bb4/1 A4/1 G4/2 F#4/5 | r/1 G4/1 A4/2 Bb4/1 C5/1 D5/5 C5/1 Bb4/1 A4/1','xo - - - ʃe ʤa ne a - - taʃ - - -'.replace('taʃ - - -','ta - - ʃe'),0,.85)
    for t in(10,20,24,26,27):f(M,'cadre',t,.5+.02*t)
    A=[('D',7),('D',7),('Eb',7),('D',7),('Gm',7),('D',7),('Cm',7),('D',7)];B=[('Gm',7),('Eb',7),('Cm',7),('D',7),('Gm/Bb',7),('Eb',7),('Cm',7),('D',7)]
    def rythme(t0,nb,v=.8,lourd=False):
        for b in range(nb):
            t=t0+7*b
            for o,k,vv in((0,'doum',1),(2,'tek',.6),(3,'doum',.85),(4,'tek',.6),(5,'doum',.8),(6,'tek',.7),(1,'ka',.4),(2.5,'ka',.35),(4.5,'ka',.35),(6.5,'ka',.4)):f(M,k,t+o,vv*v)
            f(M,'cadre',t,v);f(M,'cadre',t+3,v*.7);f(M,'cadrem',t+5,v*.7);f(M,'tamb',t+3,.6*v);f(M,'tamb',t+5,.6*v)
            if lourd:
                f(M,'gc',t,1);f(M,'taiko',t,1);f(M,'taiko',t+3,.85);f(M,'taiko',t+5,.9);f(M,'taiko',t+6,.6);f(M,'enc',t+3,.4);crash(M,t,.75 if b%4==0 else .3,b%8==0)
                for o in range(7):f(M,'tak',t+o,.3+.25*(o in(0,3,5)))
    def corde(ch,t0,v=.7,haut_=False):
        t=t0
        for c,_ in ch:
            r=ton(acc(c)[1],38)
            for o,i in((0,0),(1,0),(2,12),(3,0),(4,12),(5,0),(6,7)):M.j('basses',I('vcls'),t+o,r+i,.8,v*(1.1 if o in(0,3,5) else .7))
            for o in(0,3,5):M.j('basses',I('cbs'),t+o,ton(acc(c)[1],28),.8,v)
            for o,i in((0,0),(.5,1),(1,2),(2,1),(3,3),(3.5,2),(4,1),(5,2),(5.5,3),(6,1)):M.j('santur',I('santur'),t+o,arp(c,62,i),2.5,v*.6)
            t+=7
    def melo(t0,v=.7,k='htb'):melodie(M,k,'vent','D5/3 Eb5/1 D5/1 C5/1 Bb4/1 | A4/3 Bb4/1 A4/1 G4/1 F#4/1 | G4/3 A4/1 Bb4/1 C5/1 Bb4/1 | A4/7 | Bb4/3 C5/1 D5/1 Eb5/1 D5/1 | F#5/3 Eb5/1 D5/2 C5/1 | Eb5/1 D5/1 C5/1 Bb4/1 A4/1 G4/1 F#4/1 | D4/7',t0,v)
    rythme(T0,8,.75);corde(A,T0,.65);melo(T0);montee(M,T1,'montec')
    L1,_,_,_=chant('D5/3 C5/1 Bb4/1 A4/2 | D5/3 Eb5/1 D5/3 | G4/2 Bb4/1 A4/1 G4/1 F#4/2 | A4/6 r/1 | Bb4/3 C5/1 D5/3 | F#5/2 Eb5/1 D5/1 C5/1 A4/2 | Eb5/2 D5/1 C5/1 Bb4/1 A4/1 G4/1 | F#4/6 r/1 '*2,
      'ʃa be si jaː haː ne ɡa ʃe mi ze daʃ te man e xun do ro ʤa ne ba a taʃ e sa ɡe su ʒe de le man na me to mar'.replace('jaː haː','ja ha').replace('daʃ te','da ʃe'),T1,.9)
    rythme(T1,16,.8);corde(A*2,T1,.7);nappe(M,A*2,T1,.35,('alt','vcl'),None);rouler(M,'perc','taiko',T2-7,T2,.2,1,.5);montee(M,T2)
    def refrain(t0,nb=2,v=.9):
        ch=B*nb;rythme(t0,8*nb,.85,True);corde(ch,t0,.85);nappe(M,ch,t0,.65);motif(M,'vlns','ostinato',ch,t0,[0,1,2,1,3,2,1],1,67,.7,(1.25,.75,.8,1.1,.75,1.1,.8));t=t0
        for c,_ in ch:
            r=ton(acc(c)[1],38)
            for o in(0,3,5):M.j('cuivres',I('tbns'),t+o,[r,r+7,r+12],.9,v);M.j('cuivres',I('cors'),t+o,[r+12,r+19],.9,v*.9)
            M.j('cuivres',I('tub'),t,r,6.5,v*.8);M.j('perc',I('timb'),t,ton(r,41),0,.8);t+=7
    r7=lambda q,d:[(0,1.8),(2,.8),(3,1.8),(5,.9),(6,.8)] if q%4!=3 else [(0,2.8),(3,3.2)]
    tp='a ta ʃe si ja | xu ne za mi ne | ʃa he man bo ro | me ran | a ta ʃe si ja | du zax e ma ra | be zan be zan do | xo ran'
    refrain(T2);C1,_=voix4(B*2,r7,tp,T2,.95,[67,67,67,66,70,70,72,69]*2)
    # tambours seuls, provocation
    for b in range(8):
        t=T3+7*b;g=.6+.05*b
        for o,v in((0,1),(1,.35),(1.5,.5),(2,.7),(3,1),(4,.4),(5,.9),(6,.7),(6.5,.5)):f(M,'taiko',t+o,v*g);f(M,'doum',t+o,v*g)
        for o in np.arange(0,7,.5):f(M,'tek' if int(o*2)%3 else 'tak',t+o,.5*g)
        f(M,'enc',t+5,.5*g);M.j('basses',I('cb'),t,[38],6.8,.6);M.j('cuivres',I('tbn'),t,[38,45],5,.5+.05*b)
    crash(M,T3,.8,True);Cx,_=voix4([('D5',7),('Eb5',7)]*4,lambda q,d:[(3,.9),(5,1.2)] if q%2==0 else [(3,.7),(4,.7),(5,1.2)],'ho xa | be zan ha',T3,.95,None);montee(M,T4,v=.9);rouler(M,'perc','timb',T4-7,T4,.2,1,.5,45)
    refrain(T4,3,1.);C2,_=voix4(B*3,r7,tp,T4,1,[67,67,67,66,70,70,72,69]*3);L2,_,_,_=chant('D5/3 G5/3 r/1 | G5/2 F5/1 Eb5/4 | Eb5/2 F5/1 G5/2 Eb5/2 | F#5/6 r/1 | G5/3 D5/2 G5/2 | Bb5/2 A5/1 G5/4 | G5/1 F5/1 Eb5/1 D5/2 C5/2 | D5/6 r/1 '*2,'a taʃ xo ra - be zan ʤa ne do ʃa be de le man - ru - ha ma ra - na mi ra'.replace('taʃ','ta'),T4+56,.85);melo(T4,.6,'tpt');melo(T4+112,.6,'htb')
    for i,(c,o) in enumerate((('Gm',0),('Eb',7),('D5',14))):nappe(M,[(c,7 if i<2 else 21)],T5+o,.75);crash(M,T5+o,1,i==2);f(M,'gc',T5+o,1);f(M,'taiko',T5+o,1);M.j('cuivres',I('tbn'),T5+o,[ton(acc(c)[1],38),ton(acc(c)[1],38)+7],6 if i<2 else 14,.95)
    C3,_=voix4([('Gm',7),('Eb',7),('D',18)],lambda q,d:[(0,d-.4)],'a ta ʃa',T5,1);L3,_,_,_=chant('A4/4 Bb4/1 A4/1 G4/1 F#4/8','xo ra - - ne',T5+16,.8)
    poser_choeur(M,[a+b+c+(d if i>1 else []) for i,(a,b,c,d) in enumerate(zip(C1,C2,C3,Cx))],niv=(.75,.85,1.15,1.25));poser_solo(M,L0+L1+L2+L3,voix='af_heart+jf_alpha',plafond=360,vib=(5.8,42))
    return M,dict(orgue=-24,perc=-13.5),dict(solo=.45,choeur=.5,vent=.45,santur=.3,perc=.32),espace(2.4)
# ------------------------------------------------------------------ 5. Brother : fer, orgue saturé, choeur d'hommes
def ferrum():
    M=Morceau(138,122,5);A=[('Cm',4),('Cm',4),('Db',4),('Cm',4),('Cm',4),('Ebm',4),('Db',4),('G',4)];B=[('Cm',4),('Ab',4),('Fm',4),('G',4),('Cm',4),('Db',4),('Fm',4),('G',4)];T1,T2,T3,T4,T5,T6=32,96,160,192,256,272
    g=np.random.default_rng(8);riff=[(0,0),(.75,0),(1.5,0),(1.75,1),(2.25,0),(3,0),(3.5,-1)]
    def saturee(ch,t0,v=.8):
        # basse électrique synthétique : dents de scie désaccordées, saturées
        P=np.zeros((M.n+SR*8,),'f4');t=t0
        for c,L in ch:
            r=ton(acc(c)[1],24)
            for o,i in riff:
                h=440*2**((r+i-69)/12);m=int(.62*M.b*SR if o not in(3,3.5) else .42*M.b*SR);x=np.arange(m)/SR;y=sum(((x*h*k+q)%1)*2-1 for k,q in((1,0),(1.006,.3),(2.003,.6),(.5,.1)));y*=np.minimum(1,x/.003)*np.exp(-x*2.2);y[-400:]*=np.linspace(1,0,400);a=int((t+o)*M.b*SR);P[a:a+m]+=(y*.3*v).astype('f4')
            t+=L
        y=np.tanh(filt(P,'lowpass',1500)*3.2);y=filt(filt(y,'lowpass',3200),'highpass',38)*.20;M.ajoute('basse',np.stack([y+.25*np.roll(filt(y,'highpass',700),390),y+.25*np.roll(filt(y,'highpass',700),620)],1))
    def machine(t0,nb,v=.85,plein=False):
        for b in range(nb):
            t=t0+4*b
            for o,vv in((0,1),(.75,.6),(1.5,.8),(2.25,.6),(3,.9)):f(M,'gc',t+o,vv*v);f(M,'taiko',t+o,vv*v*.8)
            for o in(1,3):f(M,'cc',t+o,.85*v);f(M,'frein',t+o,.7*v)
            f(M,'enc',t+2.5,.55*v);
            for o in np.arange(0,4,.25):f(M,'tak',t+o,(.15+.2*((o*4)%4==2))*v)
            if plein:crash(M,t,.8 if b%4==0 else .45,b%8==0);f(M,'enc',t,.5);f(M,'enc',t+1.75,.35)
    # pas lourds, orgue grave
    for t in np.arange(0,32,2):f(M,'gc',t,.5+.4*t/32);f(M,'frein',t+1,.25+.5*t/32)
    orgue(M,[('Cm',8),('Db',8),('Cm',8),('G',8)],0,.5);saturee(A[:4],16,.7);montee(M,T1);M.j('cuivres',I('tbn'),24,[36,43],7.5,.8);C0=[[],[],[],[]]
    tl='fe rum fe rum | ne ka ne ka | san ɡwis in o re | mor te fra ter'
    hom=lambda q,d:[(0,.6),(.75,.6),(1.5,.45),(2,.9)] if q%4!=2 else [(0,.6),(.75,.6),(1.5,.45),(2,.4),(2.5,1.2)]
    C1,_=voix4(A*2,hom,tl,T1,.85,None);machine(T1,16,.8);saturee(A*2,T1);motif(M,'vcls','ostinato',A*2,T1,[0,0,1,0,2,0,1,0],.25,48,.6,(1.2,.7,.9,.7))
    for i,(c,d) in enumerate(A*2):
        r=ton(acc(c)[1],36)
        for o,k in riff:M.j('cuivres',I('tbns'),T1+4*i+o,[r+k,r+k+7],.4,.6 if i<8 else .85)
    rouler(M,'perc','cc',T2-4,T2,.2,1,.25);montee(M,T2)
    def refrain(t0,v=.95):
        ch=B*2;machine(t0,16,.95,True);saturee(ch,t0,.9);orgue(M,ch,t0,.8);nappe(M,ch,t0,.75);motif(M,'vlns','ostinato',ch,t0,[3,2,1,0,2,1,3,1],.25,67,.65,(1.2,.7,.9,.7));S=satb([c for c,_ in ch],None,((60,76),(55,70),(46,60),(34,46)));t=t0
        for (c,d),(s,a,te,b) in zip(ch,S):M.j('cuivres',I('cor'),t,[s,a],d-.1,v);M.j('cuivres',I('tbn'),t,[te,b],d-.1,v);M.j('cuivres',I('tpt'),t,[s+12 if s<70 else s],d-.1,v*.7);M.j('perc',I('timb'),t,ton(b,41),0,.9);t+=d
    rf=lambda q,d:[(0,1.4),(1.5,.45),(2,1.8)] if q%2==0 else [(0,.95),(1,.95),(2,1.8)];tr_='fra ter noks | o ku li | san ɡwi ne | ru it so l | fra ter noks | si ne me | ma nus fe | ri de i'.replace('so l','sol').replace('ru it sol','ru i sol')
    refrain(T2);C2,_=voix4(B*2,rf,tr_,T2,1,[72,72,72,71,75,73,72,74]*2)
    # chute : un battement de coeur, une voix de petite fille
    W=[('Ab',8),('Eb/G',8),('Fm',8),('G',8)];crash(M,T3,.9,True)
    for t in range(0,32,4):f(M,'gc',T3+t,.55);f(M,'gc',T3+t+.6,.4)
    motif(M,'pno','piano',W,T3,[4,None,5,None,3,None,5,None],.5,60,.4,d=3);nappe(M,W,T3,.22,('vln',),None);L1,_,_,_=chant('C5/2 Eb5/2 D5/1 C5/1 Bb4/2 | Bb4/2 G4/2 Bb4/4 | Ab4/2 C5/2 F5/3 Eb5/1 | D5/6 r/2','so ror me a do lʧe no li mo ri te lu ʃe'.replace('do lʧe','dol ʧe'),T3,.7)
    rouler(M,'perc','gc',T4-8,T4,.1,1,.25);rouler(M,'perc','cc',T4-4,T4,.1,1,.125);montee(M,T4,v=1)
    refrain(T4,1.);C3,_=voix4(B*2,rf,tr_,T4,1,[72,72,72,71,75,73,72,74]*2);L2,_,_,_=chant('G5/2 F5/1 Eb5/1 | C5/2 Eb5/2 | F5/2 G5/1 Ab5/1 | G5/4 | G5/2 F5/1 Eb5/1 | F5/2 Ab5/2 | Ab5/1 G5/1 F5/1 Eb5/1 | D5/3 r/1 '*2,'so ror me a vo ka me lu ʃe ne ɡra in san ɡwi ne fra ter do lo re i ra ma',T4,.8)
    saturee([('Cm',4)]*4,T5,1);machine(T5,4,1,True);C4,_=voix4([('Cm',4),('Db',4),('Cm',4),('G',4),('Cm',8)],lambda q,d:[(0,.6),(.75,.6),(1.5,.45),(2,.9)] if q<4 else [(0,6)],'fe rum fe rum ne ka ne ka fe rum fe rum mor te fra te re',T5,1);orgue(M,[('Cm',4),('Db',4),('Cm',4),('G',4),('Cm',9)],T5,.95);crash(M,T6,1,True);f(M,'gc',T6,1);f(M,'frein',T6,1);f(M,'enc',T6,1)
    parts=[c1+c2+c3+c4 for c1,c2,c3,c4 in zip(C1,C2,C3,C4)];parts[0]=C2[0]+C3[0]+C4[0];parts[1]=C2[1]+C3[1]+C4[1]
    poser_choeur(M,parts,niv=(.7,.85,1.25,1.35));poser_solo(M,L1+L2,voix='jf_alpha',double=.3)
    return M,dict(orgue=-18.5,perc=-13.5,cuivres=-17),dict(solo=.5,choeur=.42,perc=.25,basse=.06,orgue=.4),espace(1.9)
# ------------------------------------------------------------------ 6. ruines : orgue, harpe, soliste, choeur
def requiem():
    M=Morceau(72,172,6);A=[('F#m',3),('D',3),('A/C#',3),('E',3),('F#m',3),('D',3),('Bm',3),('C#sus4',1.5),('C#',1.5)];B=[('D',3),('E',3),('F#m',3),('A/C#',3),('D',3),('E',3),('C#/F',3),('F#m',3)];C_=[('G',3),('D/F#',3),('Bm',3),('E',3),('A',3),('F#m',3),('Bm',3),('C#',3)]
    T1,T2,T3,T4,T5=24,72,120,144,192;fh=[0,2,3,4,5,4]
    motif(M,'harpe','harpe',A,0,fh,.5,42,.45,(1.1,.8,.85),d=3);orgue(M,A,0,.3,False);montee(M,T1,v=.35)
    L1,t,_,_=chant('C#5/2 F#5/1 | E5/2 D5/1 | C#5/2 E5/1 | B4/3 | A4/1 C#5/1 F#5/1 | F#5/2 E5/1 | D5/1 C#5/1 B4/1 | C#5/3 | C#5/2 F#5/1 | A5/2 F#5/1 | E5/1 F#5/1 E5/1 | B4/3 | C#5/1 F#5/1 G#5/1 | A5/1 G#5/1 F#5/1 | F#5/1 E5/1 D5/1 | C#5/3',
      're kwi em sa ksi nok te do na lu men spe ku li se le ne ma ter ðe a li θi ni so ror me a - in tro i bo ʧi ne re lu ks - a e ter na sol ve'.replace('lu ks -','lu - -'),T1,.75)
    motif(M,'harpe','harpe',A*2,T1,fh,.5,42,.45,(1.1,.8,.85),d=3);motif(M,'pno','piano',A,T1+24,[2,None,3,None,4,None],.5,66,.35,d=3);orgue(M,A*2,T1,.32,False);nappe(M,A,T1+24,lambda t:.2+.25*(t-T1-24)/24);montee(M,T2,v=.6);rouler(M,'perc','timb',T2-3,T2,.08,.5,.125,49)
    # le choeur se lève
    h1=lambda q,d:[(0,1.9),(2,.95)] if q%2==0 else [(0,2.85)];C1,_=voix4(B*2,h1,'re kwi em | ðe os si | ni ma | e ter na | sa ksi so | ror lu | ʃe a',T2,.78,[69,71,73,73,74,76,77,78]*2)
    motif(M,'harpe','harpe',B*2,T2,fh,.5,42,.55,(1.1,.8,.85),d=3);nappe(M,B*2,T2,lambda t:.45+.25*(t-T2)/48);orgue(M,B*2,T2,.5,False);basses(M,[],0,())
    for i in range(16):f(M,'gc',T2+3*i,.35+.03*i);i>=8 and M.j('perc',I('timb'),T2+3*i,ton(acc((B*2)[i][0])[1],41),0,.4+.03*i);i>=8 and f(M,'taiko',T2+3*i+2,.3+.03*i)
    melodie(M,'cor','cuivres','A4/3 B4/3 C#5/3 A4/3 F#4/3 G#4/3 F4/3 F#4/3',T2+24,.5,tr=-12)
    # la soliste, seule sous la voûte
    f(M,'gong',T3,.4,p='cymb');orgue(M,C_,T3,.3,False);L2,t,_,_=chant('B4/1 D5/1 G5/1 | F#5/3 | D5/1 F#5/1 B5/1 | B5/2 G#5/1 | A5/1 G#5/1 E5/1 | F#5/2 C#5/1 | D5/1 E5/1 F#5/1 | F5/3','a ni ma so la in ru i na ʃe li si ne no mi ne sur ɡe o ra'.replace('ʃe li','ʧe li'),T3,.85);motif(M,'violon','cordes',C_[4:],T3+12,[2],3,69,.4,d=3)
    rouler(M,'perc','timb',T4-6,T4,.1,1,.125,49);rouler(M,'perc','gc',T4-3,T4,.1,.9,.25);montee(M,T4,v=1)
    # l'embrasement
    D=C_+B;orgue(M,D,T4,.85);nappe(M,D,T4,.85);motif(M,'vlns','ostinato',D,T4,[0,1,2,3,2,1,3,4,3,2,1,2],.25,66,.5,(1.2,.75,.85));C2,_=voix4(D,h1,'san ktus sak | sum lu | ʃe at | ðe os | a e ter | nam so | ror me a',T4,1,[74,74,74,76,76,78,74,77]+[74,76,78,76,78,80,77,78]);L3,_,_,_=chant('D5/1 G5/2 | A5/3 | B5/2 F#5/1 | G#5/3 | A5/2 E5/1 | A5/3 | F#5/1 G#5/1 A5/1 | G#5/3 | A5/2 F#5/1 | B5/3 | A5/2 B5/1 | A5/3 | F#5/1 A5/2 | B5/3 | B5/2 G#5/1 | A5/3','lu ʃe a ðe a li θi na sur ɡe so - - ror o lu men a e ter - na mi ra ʃe a - ma'.replace('ʃe','ʧe'),T4,.8);t=T4;S=satb([c for c,_ in D],None,((60,76),(55,70),(46,60),(34,46)))
    for i,((c,d),(s,a,te,b)) in enumerate(zip(D,S)):
        M.j('cuivres',I('cor'),t,[s,a],d-.1,.85);M.j('cuivres',I('tbn'),t,[te,b],d-.1,.8);M.j('cuivres',I('tub'),t,[b],d-.1,.7);M.j('perc',I('timb'),t,ton(b,41),0,.9);crash(M,t,.7 if i%4==0 else .3,i%8==0);f(M,'gc',t,.95);f(M,'taiko',t,.9);f(M,'taiko',t+1.5,.5);f(M,'taiko',t+2,.7);M.j('cloches',I('cloche'),t,ton(acc(c)[1],66),3,.55);t+=d
    E=[('D',3),('E',3),('F#',9)];orgue(M,E,T5,.8);nappe(M,E,T5,.7);C3,_=voix4(E,lambda q,d:[(0,d-.3)],'lu ʧe at',T5,.9);crash(M,T5,.7);crash(M,T5+6,.8,True);f(M,'gc',T5+6,.9);motif(M,'harpe','harpe',[('F#',6)],T5+7,[0,1,2,3,4,5,6,7,8,9,10,11],.5,42,.45,d=4);M.j('cloches',I('cloche'),T5+6,[54,66],6,.6)
    poser_choeur(M,[a+b+c for a,b,c in zip(C1,C2,C3)],nb=4,vib=(5.,20));poser_solo(M,L1+L2+L3,voix='jf_alpha',double=.25,vib=(5.2,30))
    return M,dict(perc=-16,choeur=-15,ostinato=-22,cordes=-19,piano=-23),dict(solo=.62,choeur=.75,harpe=.45,orgue=.5,perc=.45,cloches=.7),espace(4.6,.035)
TOUS=dict(sanguis=sanguis,colossos=colossos,kitsune=kitsune,atash=atash,ferrum=ferrum,requiem=requiem)
if __name__=='__main__':
    import time
    for k in sys.argv[1:]:
        t=time.time();COUPES.clear();M,vol,rev,ir=TOUS[k]();os.makedirs('sortie',exist_ok=True);np.savez('sortie/'+k,n=M.n,**{a:b.astype('f2') for a,b in M.P.items()}) if 0 else None
        y,D,lo=finir(M,vol,rev,ir,f'sortie/{k}.wav');print(k,f'{len(y)/SR:.0f} s, rendu {time.time()-t:.0f} s, pistes dB',{a:float(b) for a,b in D.items()},flush=True)

