from essai import *
with sync_playwright() as p:
    g=ouvrir(p,sys.argv[1],480,270);E=g.evaluate;R=[]
    E("()=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12)}")
    for c in 'BSVMT':
        for a in (0,1.2,2.6):
            E("""async([c,a])=>{for(const q of G.EN){if(q.effacer&&q.vivant)q.effacer();q.vivant=false;q.g.visible=false}await G.titans.prendre(c);const h=G.heros;h.etat='libre';h.juche=null;G.J.prise=null;const k=window.K_=G.naitre(c,0,0,false);G.m.ambiance(k.amb);k.etat='rode';k.att=99;k.roder=()=>{};k.capT=a;k.toucher_=()=>{};av(.3);const C=k.contours()[1]||k.contours()[0];h.pos.set(C[0],0,C[1]+C[2]+.5);h.cap=G.J.camCap=0;const x=h.pos.x,z=h.pos.z;for(let i=0;i<50;i++){h.pos.x=x;h.pos.z=z;h.vit?.set(0,0,0);G.J.camCap=Math.PI*0;h.etat='libre';av(1/60)}}""",[c,a]);R.append(vue(g,f'{c} {a}'))
    planche(R,5,'out/trou.jpg');print(g.err[:3]);g.context.browser.close()
