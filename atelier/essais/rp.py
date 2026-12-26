from essai import *
with sync_playwright() as p:
    g=recit(p,960,540);E=g.evaluate;R=[]
    t=lambda:E("[document.getElementById('jouer').textContent,document.getElementById('zero').hidden,localStorage.rw_etape||'']")
    print(t())
    for e in('rue','passage','place','pont','terrasse','parvis'):
        E("e=>{localStorage.rw_etape=e;document.getElementById('jouer').click()}",e);g.wait_for_timeout(250);E("av(2)")
        R.append(vue(g,str(E("[G.recit.etape,G.heros.pos.z.toFixed(1),G.heros.etat,!!G.recit.cine,G.recit.actif]"))))
        E("document.getElementById('acc')?.click()");g.wait_for_timeout(200);print(e,t(),E("document.getElementById('accueil').hidden"))
        if E("document.getElementById('accueil').hidden"):print(E("[...document.querySelectorAll('#pause button')].map(b=>b.id+':'+b.textContent).join()"));break
    E("document.getElementById('zero').click()");g.wait_for_timeout(200);E("av(.5)");print(E("G.recit.etape"),g.err);planche(R,3,'out/rp.jpg')
