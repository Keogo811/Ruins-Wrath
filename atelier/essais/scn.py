# planche d'une cinématique : python scn.py étape t0 n pas [colonnes]
from essai import *
et,t0,n,pas=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);co=int(sys.argv[5]) if len(sys.argv)>5 else 5
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    E("n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",et)
    g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n&&!G.recit.att&&G.recit.cine",arg=et,timeout=300000,polling=200);g.wait_for_timeout(1200)
    E("s=>{for(let i=0;i<s*60;i++)G.pas(1/60)}",t0)
    for i in range(n):
        R.append(vue(g,f'{t0+i*pas:.2f}'));E("s=>{for(let i=0;i<Math.round(s*60);i++)G.pas(1/60)}",pas)
        if g.err or E("G.recit.etape")!=et:break
    planche(R,co,'out/scn.jpg');print(len(R),E("G.recit.etape"),g.err[:3]);g.context.browser.close()
