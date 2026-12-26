from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',900,506);E=g.evaluate
    print(E('''async()=>{const L=await import('/jeu/src/langue.js');const a=await import('/jeu/src/arts.js'),ge=await import('/jeu/src/geants.js');document.getElementById('noms').checked=true;
     const jouer=(n,f)=>{for(let i=0;i<n;i++){const h=G.heros;h.pv=100;if(!h.vivant){G.J.sc.finMort();h.vivant=true;h.etat='libre'}const q=G.EN.filter(q=>q.vivant).sort((a,b)=>a.pos.distanceTo(h.pos)-b.pos.distanceTo(h.pos))[0];if(q)G.J.camCap=Math.atan2(q.pos.x-h.pos.x,q.pos.z-h.pos.z);h.fureur=90;G.e.bas.clear();if(q&&q.pos.distanceTo(h.pos)>2.5)G.e.bas.add('KeyW');const x=Math.random();if(q&&q.menace!==null&&q.menace<.2&&x<.6)cmd('coup');else if(x<.12)cmd('coup');else if(x<.2)cmd('special');else if(x<.22)cmd('esquive',{dir:[0,1]});else if(x<.24)cmd('saut');G.pas(1/60);if(f)f(i)}};
     G.difficulte('facile');for(const n of['brother','kitsune','cuman']){await G.choisir(n);for(const v of[2,4,5,7,9,10]){G.vagueA(v);jouer(1100)}}await G.choisir('kitsune','cuman');jouer(3000);await G.choisir('cuman','brother');jouer(2500);G.J.maitriser(3);
     return [...L.inconnues]}'''))
    g.evaluate("()=>{document.getElementById('hud').hidden=false}")
    print(g.err)
    for f,q in(('accueil',"for(const i of['hud','pause','choix','montage'])document.getElementById(i).hidden=true;document.getElementById('accueil').hidden=false"),('pause',"document.getElementById('accueil').hidden=true;document.getElementById('pause').hidden=false"),('choix',"document.getElementById('pause').hidden=true;document.getElementById('choix').hidden=false"),('accueil_fr',"document.getElementById('choix').hidden=true;document.getElementById('accueil').hidden=false;document.getElementById('lng').click()"),('pause_fr',"document.getElementById('accueil').hidden=true;document.getElementById('pause').hidden=false")):
        E("()=>{"+q+"}");g.wait_for_timeout(200);g.screenshot(path=f'out/la_{f}.png')
