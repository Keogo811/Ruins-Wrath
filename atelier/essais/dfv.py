# le film dans l'histoire : lecture, passage au clavier et à la souris, bouton de l'accueil ; projectiles et fontaine
from rq import *
with sync_playwright() as p:
    g=recit(p,800,450);E=g.evaluate;print('lisible',E("document.createElement('video').canPlayType('video/mp4; codecs=\"avc1.64001f\"')"))
    g.click('#voir');g.wait_for_timeout(400);print('accueil',E("[document.getElementById('film').hidden]"));g.wait_for_timeout(300);g.mouse.click(300,200);g.wait_for_timeout(300);print('fermé',E("document.getElementById('film').hidden"))
    E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)');aller(E,'passage')
    # film simulé : le navigateur d'essai ne lit pas ce format
    E("()=>{const v=document.querySelector('#film video');Object.defineProperty(v,'error',{get:()=>null});v.play=()=>Promise.resolve()}")
    aller(E,'souvenir','false');E('av(1)');print('film',E("[G.recit.etape,document.getElementById('film').hidden,!!G.recit.cine]"));g.mouse.click(300,200);E('av(.3)');print('après clic',E("[G.recit.etape,document.getElementById('film').hidden]"))
    aller(E,'souvenir','false');E('av(1)');g.keyboard.press('Enter');E('av(.3)');print('après Entrée',E("[G.recit.etape,document.getElementById('film').hidden]"))
    E('()=>{G.heros.pos.set(0,0,84);G.J.camCap=Math.PI;for(const q of G.EN){q.vivant=false;q.g.visible=false}G.recit.E[G.recit.i].maj=()=>{}}');E('av(.5)');E('()=>{G.heros.pos.set(0,0,84.5);G.J.camCap=Math.PI}');E('av(1.5)');vue(g,'').save('out/font.png');print('fontaine',E('G.J.monde.murs.filter(m=>m.decor).map(m=>+m.vis.toFixed(2))'),g.err)
