# bn.py moi contre : l'entrée du duel en images, puis le début du combat
from essai import *
a,b=sys.argv[1:3];dec=sys.argv[3] if len(sys.argv)>3 else None
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async([a,b,d])=>{G.difficulte('normale');if(d)G.decor(d);await G.choisir(a,b);window.R=G.troupe.x[0]}",[a,b,dec]);R=[];t=0
    E('()=>{let n=0;while(!G.J.entree&&n++<400)G.pas(1/60)}')
    for i in range(11):E('av(.25)');E('G.rendre()');R.append(vue(g,E('R.etat')))
    for i in range(9):E('av(.3)');E('G.rendre()');R.append(vue(g,E("R.etat+' '+(R.run?.clip.titre||R.emo?.c.id||'')+' z'+G.cam.fov.toFixed(0)")))
    planche(R,4,f'out/bn_{a}_{b}.jpg');print(g.err)
