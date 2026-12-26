# enchaînements : fin de l'ouverture -> cité, tout passer, mourir et reprendre, fin -> accueil, puis arène et duel derrière
from essai import *
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    et=lambda:E("[G.recit?.etape||'',!!G.recit?.cine,!!G.recit?.auto,G.heros.nom,Math.round(G.heros.pv),localStorage.rw_etape||'',document.getElementById('accueil').hidden]")
    E("document.getElementById('zero').click()");g.wait_for_function("window.G?.recit?.actif",timeout=200000,polling=300);g.wait_for_timeout(300);E("av(1)")
    E("G.recit.passer();av(.5)");print('ouverture passée',et())
    E("()=>{G.recit.cine=null;G.recit.aller('parvis',true);av(1);for(const q of G.EN)q.vivant=false;localStorage.rw_etape='bete'}")
    E("()=>{const b=[...document.querySelectorAll('#chaps button')].find(b=>b.dataset.c=='bete');b.click()}");g.wait_for_function("G.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(500);print('cité',et())
    vus=[]
    E("G.recit.aller('face')");g.wait_for_timeout(900)
    for i in range(80):
        E("()=>{av(.7);G.recit.passer();av(.4);if(!G.recit.cine&&!G.recit.auto&&/^[bk]\\d$/.test(G.recit.etape))G.recit.aller(G.recit.i+1)}");g.wait_for_timeout(250);e=et()
        if e[0] not in vus:vus.append(e[0]);R.append(vue(g,e[0]));print(e, E("(()=>{const r=G.m.r||G.m.rendu||G.m.renderer;return r?.info?[r.info.render.calls,r.info.render.triangles]:Object.keys(G.m).join()})()") if len(vus)<3 else '')
        if e[0]=='finc':break
    E("av(3)");g.wait_for_timeout(1500);E("av(1)");print('fin',et(),E("[...document.querySelectorAll('.panneau,#suite,#fin')].map(x=>x.id+':'+x.hidden).join()"));R.append(vue(g,'fin'));print(g.err[:4])
    for i in range(3):g.wait_for_timeout(1000);print(E("[document.getElementById('suite').hidden,getComputedStyle(document.getElementById('noir')).opacity,G.recit.actif,document.body.className]"))
    R.append(vue(g,'fin'))
    E("()=>document.querySelector('#chaps button[data-c=k1]').click()");g.wait_for_timeout(1500);E("av(6)");print('k1',et())
    E("()=>{const h=G.heros,k=G.EN.find(q=>q.vivant&&!q.allie&&q.type=='statue');h.etat='libre';h.act=null;h.inv=0;h.garde=null;h.tesq=9;h.tsaut=9;h.pv=1;G.J.subir(k,{l:0,port:9,sur:true,deg:50,recul:.2,dir:k.avant()})}");print(E("G.heros.vivant"))
    for i in range(10):E("av(1)");g.wait_for_timeout(100)
    print('après mort',et(),E("G.heros.vivant"),g.err[:4])
    for n in('fete','k3'):
        E("n=>G.recit.aller(n,true)",n);g.wait_for_timeout(1500);E("av(4)");E("G.rendre?.()");R.append(vue(g,n));print(n,E("[G.m.r.info.render.calls,G.m.r.info.render.triangles]"))
    E("()=>document.getElementById('versarene').click()");g.wait_for_timeout(1500);E("av(3)");R.append(vue(g,"arene"));print('arene',E("[G.recit?.actif,G.heros.nom,G.m.r.info.render.calls,G.m.r.info.render.triangles]"),g.err[:4]);R.append(vue(g,'arene'));planche(R,6,'out/v.jpg')
