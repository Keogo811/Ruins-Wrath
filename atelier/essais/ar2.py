from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',800,460);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}');R=[]
    E('()=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false}G.J.film=1}')
    for d in['lycoris','rempart','nef','rivage','ruines']:
        E('d=>{G.decor(d);G.heros.raz()}',d)
        for c in(0,2.1,4.2):E('c=>{G.heros.pos.set(0,0,0);G.J.camCap=c;av(.6);G.rendre()}',c);R.append(vue(g,d))
    planche(R,3,'out/ar2.jpg');print(g.err)
