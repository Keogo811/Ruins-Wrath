# et.py : étoile de choc sur un mur, vue de face puis à travers le mur
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'cuman',960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async()=>{G.difficulte('normale');G.decor('rempart');await G.choisir('cuman','kitsune')}");R=[]
    E('()=>{let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin()}')
    print(E('''()=>{const w=G.J.monde.murs.find(o=>o.x1-o.x0>8);window.W=w;return [w.x0,w.x1,w.z0,w.z1,w.h]}'''))
    for s in (1,-1):
        E('''s=>{const h=G.heros,k=G.troupe.x[0];const x=(W.x0+W.x1)/2,z=s>0?W.z1:W.z0;k.g.visible=false;h.pv=999;window.fx_=()=>{h.pos.set(x,0,(s>0?z:W.z1)+(s>0?2.2:.7));k.pos.set(x+30,0,z+30);h.cap=G.J.camCap=s>0?Math.PI:0};if(s>0)G.J.pres.etoiler(new h.pos.constructor(x,1.2,z),new h.pos.constructor(0,0,1),1.3);for(let i=0;i<40;i++){fx_();G.pas(1/60)}G.rendre()}''',s);R.append(vue(g,'s%d'%s))
    planche(R,2,'out/et.jpg');print(g.err)
