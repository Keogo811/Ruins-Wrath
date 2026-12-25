# décors : une vue de jeu et une vue d'ensemble de chacun
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',960,540);E=g.evaluate;R=[]
    g.add_style_tag(content='#hud{display:none!important}')
    E("()=>{G.reprendre=()=>{};G.vagueA(-99);G.J.dif={...G.J.dif}}")
    for n in (sys.argv[1:] or ['lycoris','rempart','nef','rivage','ruines']):
        t=E("n=>{const t=performance.now();G.J.ecole={ok:0,contre:0,rythme:1,brise:false,fini:false};G.decor(n);G.J.ecole=null;return Math.round(performance.now()-t)}",n);E("()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.heros.raz();G.heros.pos.set(0,0,-11);G.J.camCap=0;G.vagueA(0);G.J.pente=.02;for(let i=0;i<40;i++){for(const q of G.EN)q.vivant=false;G.J.ennemis.forEach(q=>q.vivant=false);G.pas(1/60);G.vagueA(0)}}");E('G.J.ecole=null')
        R.append(vue(g,n));E("()=>{G.cam.position.set(9,7,-19);G.cam.lookAt(-3,3,10);G.cam.updateMatrixWorld()}");R.append(vue(g,n+' large'));print(n,t,'ms',E("[G.lieu.boites.length,G.m.r.info.render.triangles,G.m.r.info.render.calls].join(' ')"),g.err)
    planche(R,2,'out/decors.jpg')
