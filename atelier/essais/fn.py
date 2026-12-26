# la fin du chapitre V, image par image : python fn.py début fin pas
from essai import *
a,b,pas=map(float,sys.argv[1:4])
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate
    E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",'m6c')
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape=='m6c'",timeout=200000,polling=300);g.wait_for_timeout(1200)
    E("s=>{for(let i=0;i<s*60;i++)G.pas(1/60)}",a);R=[];t=a
    while t<b:
        E("s=>{for(let i=0;i<Math.round(s*60);i++)G.pas(1/60);G.rendre()}",pas);t+=pas;R.append(vue(g,f'{t:.1f} '+str(E("G.recit.etape"))))
        if len(g.err)>1:break
    planche(R,int(sys.argv[4]) if len(sys.argv)>4 else 4,'out/fn.jpg');print(g.err[:3],len(R))
