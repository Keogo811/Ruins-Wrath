from essai import *
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;R=[]
    E("document.getElementById('jouer').click()") if E("!document.getElementById('accueil').hidden") else None
    g.wait_for_timeout(300)
    print(E("()=>{G.pauser?.();ui=window.ui;return [typeof ui,document.getElementById('film').hidden]}"))
    E("G.recit.ui?.film?.(true)");print(E("[Object.keys(G.recit).join(),document.getElementById('film').hidden]"))
    E("window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),50);G.recit.cine=null;G.recit.aller('souvenir')");
    for i in range(40):
        E("av(.05)");g.wait_for_timeout(30)
        if not E("document.getElementById('film').hidden"):break
    for t in(3.1,9.4,12.5,20):
        E("async t=>{const v=document.querySelector('#film video');v.muted=true;v.play();await new Promise(r=>{const i=setInterval(()=>{if(v.currentTime>=t){clearInterval(i);v.pause();r()}},30)})}",t);g.wait_for_timeout(300);R.append(vue(g,str(E("[document.getElementById('leg').hidden,document.querySelector('#film video').videoWidth,localStorage.rw_lang]"))))
    planche(R,2,'out/lg.jpg');print(g.err)
