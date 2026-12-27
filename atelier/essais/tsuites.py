# mises à mort et suites sur les grands : python mo.py codes heros mode(mort|vie|chaine|vif|desc) n pas
from essai import *
cs,he,mode,n,pas=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),float(sys.argv[5])
with sync_playwright() as p:
    g=ouvrir(p,he,400,225);E=g.evaluate;R=[]
    E("()=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12)}")
    for c in cs:
        for rep in range(2 if len(cs)<3 else 1):
            E("""async([c,mode])=>{for(const q of G.EN){if(q.effacer&&q.vivant)q.effacer();q.vivant=false;q.g.visible=false}const k0=await G.titans.prendre(c);const h=G.heros;h.etat='libre';h.raz?.();h.pos.set(0,0,-4);h.cap=G.J.camCap=0;G.J.prise=null;const k=window.K_=G.naitre(c,0,6,false);G.m.ambiance(k.amb);k.etat='rode';k.att=99;k.capT=Math.PI;av(.2);h.pos.set(0,0,-3);k.sceau=mode=='mort'?0:1;if(mode=='mort'||mode=='vie'){k.etat='faible';k.faible=9;av(.3);k.acheve(h,G.J)}else if(mode=='chaine')k.enchaine(h,G.J);else if(mode=='desc')k.descente(h,G.J);else k.assaut(h,G.J)}""",[c,mode])
            for i in range(n):
                R.append(vue(g,f'{c} {i} '+str(E("G.heros.etat+' '+(G.heros.ex?.T?.[G.heros.ex.i]?.g||G.heros.ex?.T?.[G.heros.ex.i]?.s||'')+' '+K_.etat+' '+Math.round(K_.pv)"))));E("s=>{G.heros.pv=100;K_.att=99;av(s)}",pas)
    planche(R,8,'out/mo.jpg');print(g.err[:3]);g.context.browser.close()
