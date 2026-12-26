from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',640,360);E=g.evaluate
    for c in sys.argv[1]:
        r=E("""async c=>{G.pauser();await G.choisir('brother',c=='-'?null:c);G.vagueA(8);for(let i=0;i<60*(c=='-'?6:8);i++){G.heros.pv=100;G.J.entree?.fin();G.pas(1/60)}const r=G.m.r;r.info.autoReset=false;r.info.reset();const t=performance.now();G.rendre();const g=r.getContext();g.finish();const d=performance.now()-t;const t1=performance.now();for(let i=0;i<30;i++)G.pas(1/60);return [c,G.defi,G.heros.vivant,G.EN.filter(q=>q.vivant).map(q=>q.type+':'+q.etat).slice(0,5).join(),G.lieu.nom,G.recit?1:0,r.info.render.calls,r.info.render.triangles,Math.round(d),((performance.now()-t1)/30).toFixed(2)]}""",c);print(r)
    print(g.err[:3]);g.context.browser.close()
