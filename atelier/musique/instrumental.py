# Versions sans aucune voix : la mélodie de la soliste passe à un instrument, les parties du choeur aux cuivres, aux cordes et à l'orgue.
import sys,time,morceaux as m
from orch import *
from compo import I,COUPES
SOLO=dict(sanguis=[('violon',0,1.),('cor',-12,.55)],colossos=[('violon',0,1.),('htb',0,.6)],kitsune=[('shaku',0,1.),('violon',0,.75)],atash=[('htb',0,1.),('violon',0,.7)],ferrum=[('violon',0,1.),('cor',-12,.6)],requiem=[('violon',0,1.),('flu',0,.55)])
CH=dict(sanguis=.8,colossos=.85,kitsune=.7,atash=.9,ferrum=.95,requiem=.75);nom=None
def solo(M,L,**k):
    L=sorted(L,key=lambda n:n[2])
    for q,(a,mi,t,d,v) in enumerate(L):
        s=L[q+1] if q+1<len(L) else None;lie=s is not None and s[2]-(t+d)<.05
        for ins,tr,g in SOLO[nom]:M.j('solo_'+ins,I(ins),t,mi+tr,d+(.10 if lie else 0),min(1,v*(.75+.25*min(1,d/2))*g+.05),hum=.004)
def choeur_(M,L,**k):
    v0=CH[nom]
    for p in range(4):
        for a,mi,t,d,v in L[p]:
            vv=min(1,v*v0);court=d<1.05
            if p<2:
                M.j('chant_cu',I('cors' if court else 'cor'),t,mi,d*.95,vv)
                if p==0 and mi>=64:M.j('chant_cu',I('tpts' if court else 'tpt'),t,mi,d*.95,vv*.8)
                M.j('chant_co',I('vlnt' if d>1.4 else 'vln'),t,mi+(12 if p==0 and mi<74 else 0),d,vv*.9)
            else:
                M.j('chant_cu',I('tbns' if court else 'tbn'),t,mi,d*.95,vv);M.j('chant_co',I('vcl'),t,mi,d,vv*.9)
            if nom in('colossos','requiem'):M.j('orgue_ch',I('orgq'),t,mi,d-.03,vv*.8,hum=.002)
m.poser_solo=solo;m.poser_choeur=choeur_
for nom in sys.argv[1:]:
    t=time.time();COUPES.clear();M,vol,rev,ir=m.TOUS[nom]();os.makedirs('sans_voix',exist_ok=True)
    ns=[a for a,*_ in SOLO[nom]];vol.update({'solo_'+ns[0]:-15.,'solo_'+ns[1]:-19.5,'chant_cu':-17.,'chant_co':-19.,'orgue_ch':-19.5});vol.pop('choeur',None);rev.update({'solo_'+a:.5 for a in ns});rev.update(chant_cu=.45,chant_co=.4,orgue_ch=.5)
    y,D,lo=finir(M,vol,rev,ir,f'sans_voix/{nom}.wav');print(nom,round(len(y)/SR),'s',round(time.time()-t),{a:float(b) for a,b in D.items()},flush=True)
