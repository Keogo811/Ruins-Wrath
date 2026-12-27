# une vie prise : les plans, codes en argument
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,sys.argv[2] if len(sys.argv)>2 else 'kitsune',480,270);E=g.evaluate;R=[]
    E("()=>{G.decor('cirque');G.J.ecole=null;G.vagueA(12)}")
    for c in sys.argv[1]:
        E("""async c=>{G.J.film=true;for(const q of G.EN){if(q.effacer&&q.vivant)q.effacer();q.vivant=false;q.g.visible=false}const k0=await G.titans.prendre(c);const h=G.heros;h.etat='libre';h.pos.set(0,0,-3);h.cap=G.J.camCap=0;G.J.prise=null;const k=window.K_=G.naitre(c,0,5,false);G.m.ambiance(k.amb);k.etat='rode';k.t=0;k.att=99;k.capT=Math.PI;av(.4);G.J.film=false;k.etat='eveil';k.t=0;k.pe_=k.cri_=0;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden')}""",c)
        for i in range(12):R.append(vue(g,c+str(i)));E("()=>{G.heros.pv=100;K_.att=99;av(.25)}")
    planche(R,6,'out/ev.jpg');print(g.err[:3]);g.context.browser.close()
