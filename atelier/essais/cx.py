# captures : lasso paré, morts relevés, accueil avec partie en cours
from essai import *
import os
exec(open('cw.py').read().split("VIDE=")[0].split("import os,subprocess,shutil")[1])
with sync_playwright() as p:
    g=ouvrir(p,'brother',640,360);E=g.evaluate;E(CACHE);E("()=>{G.decor('nef')}")
    E('''()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.J.foule.vider();const h=G.heros;h.raz();h.pos.set(0,0,-3.5);h.cap=0;G.J.camCap=0;window.e=G.naitre('w',0,3.5,false);e.J=G.J;e.naissance=9;e.cap=Math.PI;e.att=9;e.tl=99;e.leves=0;for(let i=0;i<20;i++)G.pas(1/60);e.pos.set(0,0,3.5);h.pos.set(0,0,-3.5);G.J.tombes=[{type:'statue',x:-2.6,z:1.2,t:G.J.temps},{type:'danseuse',x:2.6,z:1.6,t:G.J.temps}];
      G.J.prise=()=>{const c=G.cam,m=G.heros.pos.clone().lerp(e.pos,.45);c.fov=48;c.updateProjectionMatrix();c.up.set(0,1,0);c.position.set(5.4,1.7,m.z-1.4);c.lookAt(0,1.35,m.z+.2)};window.F=0;window.N=0}''')
    film(g,'lasso',150,"const t=i*2+k,h=G.heros;h.pv=100;for(const q of G.EN)if(q!==e&&q.vivant)q.att=9;if(t==2){e.tl=0}if(t>4&&t<200)e.att=9;if(t==70)e.tl=0;if(t==150){e.etat='lace';e.t2=0;e.res_=e.fini_=0;e.parti=false;e.lueur=false;e.loin=26;e.vol=false;e.T0=.62;e.arr=1;e.passer('l',.1);window.F=1}if(window.F==1&&e.menace!==null&&e.menace<e.fen*.55){cmd('coup');F=2}if(F==2&&e.etat=='faible'&&++N>14){h.fureur=100;cmd('special');F=3}if(e.etat=='marche'&&t<150)e.pos.set(0,0,3.5)")
    print(g.err[:2],E("e.etat+' '+G.heros.etat"));g.context.browser.close()
    g=recit(p,960,540);g.evaluate("()=>{localStorage.rw_etape='m2'}");g.evaluate("location.reload()");g.wait_for_timeout(1500);g.wait_for_function('!document.getElementById("jouer").disabled',timeout=200000,polling=300);g.wait_for_timeout(900);g.screenshot(path='out/ah2.png');g.set_viewport_size(dict(width=1600,height=900));g.wait_for_timeout(700);g.screenshot(path='out/ah3.png');print(g.err)
