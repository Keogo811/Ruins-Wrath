from essai import *
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate
    for n in sys.argv[1:]:
        E("async n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",n);g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==\"%s\""%n,timeout=200000,polling=300);g.wait_for_timeout(900);E("()=>{for(let i=0;i<150;i++)G.pas(1/60)}")
        print(n,E("()=>{const i=G.m.r.info;i.autoReset=false;i.reset();G.rendre();const r=[i.render.calls,i.render.triangles];i.autoReset=true;const t=performance.now();for(let k=0;k<120;k++)G.pas(1/60);return r.join(' appels, ')+' triangles, '+((performance.now()-t)/120).toFixed(2)+' ms/pas '+G.EN.filter(q=>q.vivant).length+' ennemis'}"),g.err[:2],flush=True)
    g.evaluate("()=>{}");g.keyboard.press('Escape')
