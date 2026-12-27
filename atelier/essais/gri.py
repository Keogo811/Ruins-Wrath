# escalade en plein combat : python gri.py code heros n pas
from essai import *
c,he,n,pas=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4])
with sync_playwright() as p:
    g=ouvrir(p,he,480,270);E=g.evaluate;R=[]
    E("""async c=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12);for(const q of G.EN){q.vivant=false;q.g.visible=false}const k0=await G.titans.prendre(c);const h=G.heros;h.pos.set(0,0,-5);h.cap=G.J.camCap=0;const k=window.K_=G.naitre(c,0,5,false);G.m.ambiance(k.amb);k.etat='rode';k.t=0;k.att=.9;k.capT=Math.PI;G.e.direction=()=>[0,1,1];av(.3);cmd('saut');window.JU=0;const P0=G.pas;window.T_=0;G.pas=dt=>{P0(dt);T_+=dt;h.pv=100;const x=K_.tp.x-h.pos.x,z=K_.tp.z-h.pos.z;if(!h.juche)G.J.camCap=Math.atan2(x,z);if(h.juche){JU+=dt;if((T_*60|0)%20==0)cmd('coup')}else if(!h.air&&(T_*60|0)%50==0)cmd('saut');else if(h.air&&(T_*60|0)%25==12)cmd('saut')}}""",c)
    for i in range(n):
        E("s=>av(s)",pas);R.append(vue(g,f'{i} '+str(E("[G.heros.etat,G.heros.juche?'J'+G.heros.juche.i+(G.heros.juche.clip?'c':''):'',K_.etat,K_.nomA,Math.round(K_.pv),Math.round(K_.garde),G.heros.pos.y.toFixed(1)].join(' ')"))))
    planche(R,6,'out/gri.jpg');print(E("JU.toFixed(1)"),g.err[:3]);g.context.browser.close()
