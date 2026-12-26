# écrans de progression : python pg.py
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',1280,720);E=g.evaluate;R=[]
    E("()=>{G.pauser()}")
    E("async()=>{const P=(await import('/jeu/src/progres.js')).progres;window.P=P;P.d.c={exec:40,parades:64,esquives:30,serie:61,rang:6,geants:3,tues:420,terreur:2,run:12,coeurs:4};P.plus('x');P.verifier()}");g.wait_for_timeout(700);R.append(vue(g,'toast'))
    E("()=>{P.page()}");g.wait_for_timeout(200);R.append(vue(g,'exploits'));E("()=>{document.getElementById('exploits').hidden=true}")
    E("async()=>{await G.choisir('brother',null,true);document.getElementById('hud').hidden=false;document.getElementById('pause').hidden=true;G.vagueA?.(1);window.J=G.J}")
    E("()=>{for(let i=0;i<500;i++){G.pas(1/60);for(const q of G.EN)if(q.vivant&&q.naissance>.5&&!q.geant){G.J.style.add('k'+i,18);q.lache?.();q.blesser(9999,'torse',[0,1,0],1,G.heros.pos.clone().set(0,0,1),G.J)}if(!document.getElementById('pactes').hidden)break}}")
    g.wait_for_timeout(300);R.append(vue(g,'pactes'));print(E("[G.bilan().vague,JSON.stringify(G.J.style.s)]"))
    g.wait_for_timeout(400);g.keyboard.press('Digit2');g.wait_for_timeout(200);E("()=>{G.pauser();for(let i=0;i<150;i++)G.pas(1/60);for(let i=0;i<14;i++)G.J.style.add('z'+i,20);for(let i=0;i<9;i++){G.J.compter();G.pas(1/60)}}");R.append(vue(g,'vague'));print(E("JSON.stringify([G.J.style.run,G.J.P])"))
    E("()=>{const h=G.heros;h.inv=0;h.pv=1;G.J.subir({fen:0,rouge:true,vivant:true,geant:false,type:'x',pos:h.pos.clone()},{l:0,port:1,sur:true,deg:99,recul:.2,dir:h.pos.clone().set(0,0,1)});for(let i=0;i<400&&document.getElementById('bilan').hidden;i++)G.pas(1/60)}");g.wait_for_timeout(200);R.append(vue(g,'bilan'))
    E("()=>{document.getElementById('bilan').hidden=true;document.getElementById('hud').hidden=true;document.getElementById('traverse').click()}");g.wait_for_timeout(500);R.append(vue(g,'choix'))
    E("()=>{document.getElementById('retour').click()}");g.wait_for_timeout(300);E("()=>{document.getElementById('accueil').hidden=false}");R.append(vue(g,'accueil'))
    print(g.err[:5]);planche(R,2,'out/pg.jpg');im=Image.open('out/pg.jpg');im.resize((im.width*3//4,im.height*3//4)).save('out/pg.jpg',quality=88);g.context.browser.close()
