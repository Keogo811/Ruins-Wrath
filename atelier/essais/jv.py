# captures en jeu d'étapes de la campagne : python jv.py étape:secondes:z:cap[:js] …
from essai import *
with sync_playwright() as p:
    g=recit(p,960,540);E=g.evaluate;R=[]
    for q in sys.argv[2:]:
        et,t,z,cap,*js=q.split(':',4)
        E("n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",et)
        g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n&&!G.recit.att",arg=et,timeout=300000,polling=300);g.wait_for_timeout(1500)
        E("([t,z,c,js])=>{for(let i=0;i<t*60;i++){G.heros.pv=100;G.pas(1/60)}const h=G.heros;if(z){h.pos.z=z;h.pos.x=0;h.pos.y=0;h.vy=0}G.J.camCap=c;h.cap=c;G.J.pente=-.10;if(js)(0,eval)(js);for(let i=0;i<40;i++){h.pv=100;G.pas(1/60)}G.rendre()}",[float(t),float(z),float(cap),js[0] if js else ''])
        R.append(vue(g,q[:60]))
        if g.err:print(q,g.err[:2]);break
    planche(R,int(sys.argv[1]),'out/jv.jpg');print(g.err[:3])
