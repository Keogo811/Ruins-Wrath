# un ennemi en action, vu par une caméra posée : python halo.py code n pas "js avant" [heros] [decor]
from essai import *
code=sys.argv[1];n=int(sys.argv[2]);pas=float(sys.argv[3]);js=sys.argv[4] if len(sys.argv)>4 else '';he=sys.argv[5] if len(sys.argv)>5 else 'brother';de=sys.argv[6] if len(sys.argv)>6 else 'nef'
with sync_playwright() as p:
    g=ouvrir(p,he,640,360);E=g.evaluate;R=[]
    E("""async([c,js,de])=>{G.decor(de);G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');for(const q of G.EN){q.vivant=false;q.g.visible=false}G.vagueA(12);const h=G.heros;h.pos.set(0,0,-4);h.cap=G.J.camCap=0;const k=window.K_=G.naitre(c,0,5,'cr'.includes(c));k.naissance=9;window.CAM=null;const vu=G.rendre;await (new Function('k','h','J','G','return (async()=>{'+js+'})()'))(k,h,G.J,G)}""",[code,js,de])
    for i in range(n):
        E("s=>{G.heros.pv=100;av(s);if(window.CAM)CAM();}",pas);R.append(vue(g,f'{i} '+str(E("[K_.etat,K_.nomA||'',Math.round(K_.pv)].join(' ')"))))
    planche(R,4,'out/halo.jpg');print(g.err[:3]);g.context.browser.close()
