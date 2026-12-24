from rq import *
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;g.click('#jouer');g.wait_for_timeout(4000);M="import('/jeu/src/musique.js').then(m=>m.etatMusique())"
    print(E(M));E(BOT);E('av(1)')
    for n,s in(('rue',2),('passage',1),('place',6),('pont',1),('parvis',1)):
        aller(E,n);E('s=>jouer(s)',s);g.wait_for_timeout(3000);print(n,E(M))
    aller(E,'place');E('jouer(3)');print('place',E('()=>{GX=0;G.rendre();const i=G.m.r.info.render;const t=performance.now();for(let k=0;k<120;k++)G.pas(1/60);return [i.calls,i.triangles,+((performance.now()-t)/120).toFixed(2)]}'.replace('GX=0;','')))
    aller(E,'pont');E('av(3)');print('pont',E('()=>{G.rendre();const i=G.m.r.info.render;return [i.calls,i.triangles,G.recit.fl.etat()]}'));print(E("import('/jeu/src/sons.js').then(m=>m.etatRecit())"),g.err)
