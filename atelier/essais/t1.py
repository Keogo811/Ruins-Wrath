from essai import *
import random
with sync_playwright() as p:
    for n in ['brother','kitsune','cuman']:
        g=ouvrir(p,n,640,400);s=lambda t:g.evaluate('t=>av(t)',t);E=g.evaluate
        g.on('requestfailed',lambda r:print('ECHEC',r.url) if '127.0.0.1' in r.url else 0)
        SU='''(q)=>{for(let i=0;i<1500;i++){G.pas(1/60);const r=G.EN[0].menace;if(r!==null&&r<=q)return +r.toFixed(2)}return -1}'''
        E('G.mode(true)');s(1);L=[]
        for i in range(3):r=E(SU,.3);E('cmd("coup")');s(1.6);L.append(r)
        print(n,'parades au bouton',L,E('JSON.stringify(G.J.ecole)'))
        for i,d in enumerate([[0,-1],[1,0],[-1,0],[0,-1]]):
            r=E(SU,.3);E('d=>cmd("esquive",{dir:d})',d);s(.55);E('cmd("coup")');s(1.6)
        print('   esquive puis contre',E('JSON.stringify(G.J.ecole)'),g.err)
        # durée d'exécution, distances des élans, marche
        E('()=>{G.mode(false);G.vagueA(0)}');s(1.5)
        for d,x in (('avant',[0,1]),('arriere',[0,-1]),('cote',[1,0])):
            E('()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.vagueA(0);G.J.camCap=0;G.heros.pos.set(0,0,-13);G.heros.etat="libre";G.heros.vloc=0}');s(.05);a=E('G.heros.pos.toArray()');E('d=>cmd("esquive",{dir:d})',x);s(.6);b=E('G.heros.pos.toArray()');print('   élan',d,round(((a[0]-b[0])**2+(a[2]-b[2])**2)**.5,2),end=' ')
        E('()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}const q=G.EN[0];q.naitre(0,-9,false);q.naissance=9;q.etat="faible";q.faible=9;q.pv=10;G.heros.pos.set(0,0,-13)}');s(.2);E('cmd("special")');t=0
        while t<6:
            s(1/60);t+=1/60
            if E('G.heros.etat')!='exec' and t>.1:break
        print('exécution',round(t,2),'s')
        # jeu au hasard, géants compris
        random.seed(5);E('G.vagueA(2)');nan=0;t0=__import__('time').time()
        for i in range(110):
            q=random.choice(['coup','coup','coup','special','esquive','saut','saut','recharge']);E('([q,x,z,c,t])=>{cmd(q,{dir:x||z?[x,x?0:z]:[0,1]});G.e.bas.clear();if(c)G.e.bas.add("KeyW");if(c>1)G.e.bas.add("ShiftLeft");G.e.tir=t;G.heros.pv=Math.max(G.heros.pv,60)}',[q,random.choice([-1,0,0,1]),random.choice([-1,1,1]),random.choice([0,1,2]),random.random()<.2]);s(random.uniform(.05,.5))
            nan+=E('()=>[G.heros.pos,...G.EN.map(q=>q.pos),G.cam.position].some(p=>!isFinite(p.x+p.y+p.z)||Math.abs(p.y)>60)')
            if i%36==35:E('G.rendre()')
        print('   hasard',E('JSON.stringify(G.bilan())'),'positions fausses',nan,'erreurs',g.err,'bloqué',E('G.heros.etat'),'musique',E('import("/jeu/src/musique.js").then(m=>JSON.stringify(m.etatMusique()))'))
        print('   pas de jeu ms',E('()=>{const t=performance.now();for(let i=0;i<300;i++)G.pas(1/60);return +((performance.now()-t)/300).toFixed(2)}'));g.close()
