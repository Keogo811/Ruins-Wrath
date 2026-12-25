# sl.py : le sillage de Kitsune, joueuse puis rivale
from essai import *
with sync_playwright() as p:
    A=[]
    g=ouvrir(p,'kitsune',960,540);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}')
    E("async()=>{G.decor('rempart');await G.choisir('kitsune','cuman');window.R=G.troupe.x[0];let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();R.pos.set(0,0,14);for(let i=0;i<20;i++)G.pas(1/60)}")
    for nom,cmdt in [('dash côté','G.heros.commande({q:"esquive",dir:[1,0]},G.J)'),('saut','G.heros.commande({q:"saut"},G.J)'),('dash avant','G.heros.commande({q:"esquive",dir:[0,1]},G.J)')]:
        E('()=>{const h=G.heros;h.pos.set(0,0,0);R.pos.set(0,0,16);R.etat="marche";h.etat="libre";h.act=null;h.pv=100;for(let i=0;i<20;i++){R.pos.set(0,0,16);G.pas(1/60)}}');E('()=>{%s}'%cmdt)
        for i in range(4):E('()=>{for(let i=0;i<5;i++){R.pos.set(3,0,16);G.pas(1/60)}G.rendre()}');A.append(vue(g,nom))
    g.close();g=ouvrir(p,'brother',960,540);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}')
    E("async()=>{G.decor('ruines');await G.choisir('brother','kitsune');window.R=G.troupe.x[0];let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin()}")
    for o in ['{da:2.4,r:3.4}','{H:2.4,r:2.4}']:
        E('o=>{const h=G.heros;h.pos.set(0,0,0);h.pv=100;h.etat="libre";R.scene=null;R.etat="marche";R.pos.set(0,0,5);R.hy=0;G.J.camCap=0;for(let i=0;i<10;i++){R.pos.set(-2.5,0,4);R.att=9;G.pas(1/60)}R.glisser(G.J,h,{...eval("("+o+")"),puis:"rien"})}',o)
        for i in range(4):E('()=>{for(let i=0;i<5;i++){G.J.camCap=0;G.pas(1/60)}G.rendre()}');A.append(vue(g,o))
    planche(A,4,'out/sl.jpg');print(g.err)
