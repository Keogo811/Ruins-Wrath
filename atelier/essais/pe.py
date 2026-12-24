# peur : exécutions enchaînées, panique, fuite, retour ; voix jouées
from essai import *
with sync_playwright() as p:
    for n in (sys.argv[1:] or ['brother','kitsune','cuman']):
        g=ouvrir(p,n,960,540);E=g.evaluate;s=lambda t:E('t=>av(t)',t);R=[]
        E('''async()=>{window.S=await import('/jeu/src/sons.js');await S.reveiller()}''');print(n,'son',E('JSON.stringify(S.etat())'))
        E('''()=>{G.vagueA(0);G.J.dif={...G.J.dif,jetons:0,loin:0};for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.heros.raz();G.heros.pos.set(0,0,-4);let i=0;for(const c of ['s','s','s','s','f','f','t','t','o','o','g']){const a=i++*.571,r=5;const q=G.naitre(c,Math.sin(a)*r,-4+Math.cos(a)*r,false);q.naissance=9;q.att=99}window.suivi=[]}''')
        s(.3)
        for k in range(5):
            r=E('''()=>{const h=G.heros;let b=null,bd=99;for(const q of G.EN){if(!q.vivant||q.absente||q.geant)continue;const d=q.pos.distanceTo(h.pos);if(d<bd){bd=d;b=q}}if(!b)return null;if(!(b.peur>0))b.etat='faible',b.faible=9;h.pos.copy(b.pos).add({x:1.4,y:0,z:0});G.J.camCap=-Math.PI/2;cmd('special');av(.05);return [b.type,h.etat,b.peur>0]}''')
            t=0
            while E('G.heros.etat')=='exec' and t<4:s(.05);t+=.05
            s(.35);R.append(vue(g,f'exec {k+1}'))
            print('  ',r,'peur',E('+G.J.effroi.toFixed(0)'),'chaîne',E('G.J.chaine'),'en panique',E('G.EN.filter(q=>q.vivant&&q.peur>0).map(q=>q.type+" "+q.pos.distanceTo(G.heros.pos).toFixed(1))'),'voix',E('Object.keys(S.etat().der).filter(k=>k.startsWith("voix"))'))
        for i in range(5):
            s(.8);R.append(vue(g,f'fuite {i}'));print('   fuite',E('G.EN.filter(q=>q.vivant).map(q=>q.type+":"+(q.peur>0?"P":"-")+q.mode.slice(0,7)+" "+q.pos.distanceTo(G.heros.pos).toFixed(1))'))
        s(7);print('   après',E('+G.J.effroi.toFixed(0)'),E('G.EN.filter(q=>q.vivant).map(q=>q.type+":"+(q.peur>0?"P":"-")+q.etat+" "+q.pos.distanceTo(G.heros.pos).toFixed(1))'))
        planche(R,4,f'out/pe_{n}.jpg');print(g.err);g.close()
