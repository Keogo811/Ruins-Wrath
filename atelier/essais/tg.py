# la marée condensée, puis le coeur de la Grappe : tg.py combattant
from essai import *
n=sys.argv[1];seul=len(sys.argv)>2
with sync_playwright() as p:
    g=ouvrir(p,n,700,450);E=g.evaluate;g.add_style_tag(content='#hud,#pause,#annonce{display:none!important}');E("()=>{window.pas=av;G.decor('rempart')}")
    E("()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.J.maree.naitre(120);const h=G.heros;h.pos.set(0,0,-5);h.cap=0;G.J.camCap=0;pas(2.5);const M=G.J.maree;M.tuer(M.O.slice(0,100),null)}")
    R=[]
    for i in range(0 if seul else 4):E('()=>{G.heros.pv=100;pas(.4)}');E('G.rendre()');R.append(vue(g,'marée '+E("[G.J.maree.O.length,G.J.maree.noyau?.etat,G.J.maree.noyau?.ech.toFixed(2)].join()")))
    if not seul:print(E("(()=>{const f=G.J.faible(G.heros.pos);if(!f)return 'rien';G.heros.executer(f,G.J);return [f.type,G.heros.ex.clip.titre].join()})()"))
    for i in range(0 if seul else 10):E('pas(.15)');E('G.rendre()');R.append(vue(g,'%s'%E("[G.heros.etat,G.J.maree.vivant,G.J.maree.O.length].join()")))
    if R:planche(R,5,f'out/tg_m_{n}.jpg');print(g.err);R=[]
    E("()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.J.foule.vider();G.decor('lycoris');const q=G.troupe.r[0];q.J=G.J;q.naitre(0,0);q.pos.set(0,0,-1);q.cap=Math.PI;const h=G.heros;h.raz();G.J.mcx.vider();h.pos.set(0,0,-6.5);h.cap=0;G.J.camCap=0;pas(2.4);q.pv=300;q.etat='faible';q.faible=9;q.effeuiller(G.J,40,null,h.pos.clone());G.J.foule.vider();h.pos.set(0,0,-6.5);h.executer(q,G.J)}");print(E("G.heros.ex?.geant?.titre"))
    k=0
    while k<34 and (k<3 or E("G.heros.etat")=='exec'):E('pas(.16)');E('G.rendre()');R.append(vue(g,'%.2f'%(k*.16)));k+=1
    planche(R[:30],6,f'out/tg_g_{n}.jpg');print(len(R),g.err)
    R=[];E("()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.J.foule.vider();G.decor('rivage');const q=G.EN.find(q=>q.type=='statue');q.J=G.J;q.naitre(0,0,true);q.naissance=99;q.dt0=0;q.pos.set(0,0,-1);q.cap=Math.PI;const h=G.heros;h.raz();G.J.mcx.vider();h.pos.set(0,0,-7);h.cap=0;G.J.camCap=0;pas(.6);q.etat='faible';q.faible=9;h.choixG=0;h.executer(q,G.J);h.choixG=undefined}")
    k=0
    while k<34 and (k<3 or E("G.heros.etat")=='exec'):E('pas(.17)');E('G.rendre()');R.append(vue(g,'%.2f %s'%(k*.17,E("G.J.mcx.L.length"))));k+=1
    planche(R[-24:],6,f'out/tg_c_{n}.jpg');print(len(R),g.err)
