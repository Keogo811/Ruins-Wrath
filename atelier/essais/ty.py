# ty.py : la ville, caméra contre les façades ; puis le menu Duel, clic par clic
from rq import *
if len(sys.argv)<2:
 with sync_playwright() as p:
    g=recit(p,860,484);E=g.evaluate;R=[];g.add_style_tag(content='#accueil{display:none!important}')
    for x,z,c in((-3.6,30,1.57),(3.4,30,-1.57),(-8,4,1.2),(2.6,52,-1.57),(-2.6,52,.3),(14,88,-1.57)):
        E("([x,z,c])=>{const h=G.heros;h.raz();h.pos.set(x,0,z);G.lieu.pousser(h.pos,.34);h.cap=G.J.camCap=c;const cd=G.recit;for(let i=0;i<40;i++){h.maj(1/60,G.J)}const J=G.J;G.cam.position.set(h.pos.x-Math.sin(c)*3,2,h.pos.z-Math.cos(c)*3);G.cam.lookAt(h.pos.x,1.4,h.pos.z);G.cam.updateMatrixWorld();G.m.perce=true;G.m.enceinte=0;G.J.scene.updateMatrixWorld(true)}",[x,z,c]);E('G.rendre()');R.append(vue(g,f'{x},{z}'))
    planche(R,3,'out/ty.jpg');print(g.err)
with sync_playwright() as p:
    g=recit(p,1100,620);E=g.evaluate;S=[]
    def im(n):S.append(vue(g,n))
    im('accueil');g.click('#duo');im('1');g.click('[data-n=kitsune]');im('2 '+E("document.getElementById('cho').textContent"));g.click('#retour');print(E("document.getElementById('cho').textContent"));g.click('[data-n=kitsune]');g.click('[data-n=brother]');g.wait_for_function('!document.getElementById("pause").hidden',timeout=200000,polling=400);im('pause');g.click('#go');g.wait_for_timeout(300)
    E('av(4)');E('G.rendre()');im('duel');print(E("[G.duel,document.getElementById('hud').className,document.getElementById('ent').hidden]"))
    E("document.getElementById('chg').click()");im('changer');print(E("JSON.stringify([...document.querySelectorAll('#choix header,#retour,#trio,#trio img')].map(e=>[e.id||e.tagName,...Object.values(e.getBoundingClientRect().toJSON()).slice(0,4).map(Math.round)]))"));planche(S,3,'out/ty2.jpg');[E("q=>document.querySelector(q).click()",q) for q in('#retour','#arene','[data-n=cuman]')];g.wait_for_function('!document.getElementById("pause").hidden',timeout=200000,polling=400);E("document.getElementById('go').click()");E('av(4)');E('G.rendre()');im('arène ensuite');print(E("[G.duel,G.EN.filter(q=>q.vivant).map(q=>q.type).join(),document.getElementById('hud').className]"),g.err)
    planche(S,3,'out/ty2.jpg')
