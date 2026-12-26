# exécutions à deux : python en2.py [camp]
from essai import *
camp=sys.argv[1]
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    E("async n=>{[...document.querySelectorAll('#chaps button')].find(b=>b.dataset.c=='bete').dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",'d3')
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.duo.on",timeout=200000,polling=300);g.wait_for_timeout(900);E("()=>{document.getElementById('hud').style.opacity=0;const d=document.getElementById('hud');for(const n of document.querySelectorAll('body>*'))if(n.tagName!='CANVAS')n.style.visibility='hidden'}")
    for i in range(2):
        E("""([c,i])=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.scene=null;q.g.visible=false}G.recit.duo.comp.etat='libre';if(G.heros.nom!=c)G.recit.duo.echanger();for(let k=0;k<400&&G.heros.etat=='exec';k++)G.pas(1/60);const h=G.heros;h.etat='libre';h.pos.set(0,0,46);h.cap=0;G.J.camCap=0;G.J.temps;const co=G.recit.duo.comp;co.pos.set(4,0,43);co.etat='libre';co.ko=0;const q=G.EN.filter(q=>q.type==['statue','danseuse','porcelaine'][i])[0];q.J=G.J;q.naitre(.4,47.4,false);q.naissance=99;q.dt0=0;q.pv=8;q.etat='faible';q.faible=9;for(let k=0;k<500&&i;k++)G.J.temps;window.Q=q}""",[camp,i])
        E("()=>{const J=G.J;Object.defineProperty(J,'temps',{configurable:true,get:()=>performance.now()*10,set(){}})}");g.wait_for_timeout(900)
        E("()=>{G.heros.executer(Q,G.J)}");t=0
        for k in range(21):
            E("()=>{for(let i=0;i<7;i++)G.pas(1/60)}");x=E("()=>[G.heros.ex?.t?.toFixed(2),G.recit.duo.comp.etat,G.heros.etat,Q.vivant].join(' ')");R.append(vue(g,x))
    print(g.err[:3]);planche(R,7,'out/en2.jpg');im=Image.open('out/en2.jpg');im.resize((im.width*55//100,im.height*55//100)).save('out/en2.jpg',quality=88);g.context.browser.close()
