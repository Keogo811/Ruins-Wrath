# quitter au milieu d'une scène puis reprendre au combat du Champion : reste-t-il quelque chose ?
from essai import *
src2=open('clo.py').read();DET=src2[src2.index('E("""async()=>')+5:src2.index('""")')]
with sync_playwright() as p:
    g=recit(p,480,270);E=g.evaluate;R=[];E("()=>{window.bot={t:0}}")
    def aller(et):
        E("E_=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=E_;b.click()}",et)
        g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=300000,polling=300);g.wait_for_timeout(2500)
    aller('boss');E(DET);E("()=>{for(let i=0;i<40;i++)G.pas(1/60)}")
    base=E("G.J.scene.children.filter(o=>o.visible).length");print('base',base)
    for et,n in [('m5c',900),('w1c',300),('w2c',100),('x1c',60),('m1c',200),('d2c',150),('v1c',300),('m6c',500)]:
        aller(et);E("n=>{for(let i=0;i<n;i++)G.pas(1/60)}",n);c0=E("[G.recit.etape,G.J.scene.children.filter(o=>o.visible).length]")
        aller('boss');E("()=>{for(let i=0;i<40;i++)G.pas(1/60)}")
        c=E("()=>{const c=DBL();return[c.brother.size,c.kitsune.size,G.J.scene.children.filter(o=>o.visible).length]}");print(et,c0,c,flush=True);R.append(vue(g,et))
    print(g.err[:3]);planche(R,4,'out/quit.jpg');g.context.browser.close()
