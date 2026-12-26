from essai import *
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate
    for n in('b3','d3','m2','m4'):
        E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",n)
        g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n",arg=n,timeout=200000,polling=300);g.wait_for_timeout(1200)
        print(n,E("()=>{for(let i=0;i<200;i++)G.pas(1/60);G.J.heros.inv=99;const r=G.m.r;r.info.autoReset=false;r.info.reset();G.rendre();const o=[r.info.render.calls,r.info.render.triangles,r.info.memory.geometries,r.info.memory.textures];r.info.autoReset=true;const a=performance.now();for(let i=0;i<120;i++)G.pas(1/60);return [...o,((performance.now()-a)/120).toFixed(2)+'ms',G.EN.filter(q=>q.vivant).length].join(' ')}"),g.err[:2]);g.screenshot(path=f'out/pe_{n}.png')
