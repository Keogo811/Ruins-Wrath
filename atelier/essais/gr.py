# exécutions de groupe : python gr.py heros n (2|3) pas
from essai import *
he=sys.argv[1];nb=int(sys.argv[2]);pas=float(sys.argv[3])
with sync_playwright() as p:
    g=ouvrir(p,he,640,360);E=g.evaluate;R=[]
    E("""async()=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12);window.vus_=[]}""")
    for sc in range(2):
        E("""([nb,sc])=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.scene=null}const h=G.heros;h.etat='libre';h.pos.set(0,0,-6);h.cap=G.J.camCap=0;av(.05);const V=h.pos.clone();const L=['s','f','t'].slice(0,nb).map((c,i)=>{const k=G.naitre(c,[0,1.6,-1.7][i],-6+[1.8,2.4,2.2][i],false);k.naissance=9;k.sceau=0;k.att=99;return k});av(.05);for(const k of L)k.naissance=9;L[0].etat='faible';L[0].faible=9;Object.defineProperty(G.J,'temps',{configurable:true,value:1000+sc*50});h.executer(L[0],G.J);vus_.push(h.ex?.groupe?.titre)}""",[nb,sc])
        for i in range(12):
            E("s=>av(s)",pas);R.append(vue(g,f'{sc} {i} '+str(E("(G.heros.ex?.t||0).toFixed(2)+' '+G.heros.etat"))))
    planche(R,4,f'out/gr_{he}.jpg');print(E("vus_"),g.err[:4]);g.context.browser.close()
