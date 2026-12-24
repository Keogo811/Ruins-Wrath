# grandes images de l'histoire, coût du rendu, aide affichée à un joueur immobile
from rj import *
import sys
def aller(E,n,re='true'):E("n=>{G.recit.cine=null;G.recit.titre=false;G.recit.pause=0;document.body.classList.remove('cine');for(const i of['ph','pb'])document.getElementById(i).style.visibility='hidden';const N=document.getElementById('noir');N.style.transition='none';N.style.opacity=0;G.heros.piv.rotation.set(0,0,0);G.recit.apres.length=0;G.recit.aller(n,"+re+")}",n)
if __name__=='__main__':
  with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;R=[];V=lambda t:R.append(vue(g,t));cout=lambda n:print(n,E('()=>{G.rendre();const t=performance.now();for(let i=0;i<60;i++)G.pas(1/60);return [G.m.r.info.render.calls,G.m.r.info.render.triangles,+((performance.now()-t)/60).toFixed(2)]}'))
    g.screenshot(path='out/accueil.png');E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)')
    aller(E,'reveil','false');E('av(5.6)');V('réveil');E("cmd('coup')");E('av(1.1)');V('exécution')
    for i in range(60):
        E('av(1/30)')
        if E("document.getElementById('titre').className")!='':break
    E('av(.1)');V('titre');cout('cour');E('av(9)');V('immobile 9 s '+str(E('G.recit.g&&G.recit.g[0]')))
    aller(E,'rue');E('jouer(2.6)');V('rue');cout('rue')
    aller(E,'passage');E('bot.r=0');E('()=>{G.recit.lecon=2;G.J.dir}');
    for i in range(200):
        E('()=>{G.e.bas.clear();if(G.heros.pos.z<57)G.e.bas.add("KeyW");G.pas(1/30)}')
        if E("G.recit.tempoV,G.recit.g&&G.recit.g[0]=='cd'"):break
    E('av(.1)');V('parade');print('gel',E('[G.EN.find(q=>q.vivant)?.menace,G.heros.pv]'));E('av(2)');V('parade +2 s '+str(E('G.EN.find(q=>q.vivant)?.menace')));E("cmd('coup')");E('av(.5)');V('contre '+E('G.heros.etat'))
    aller(E,'place');E('jouer(.4)');V('place');cout('place');E('jouer(5)');V('place 5 s');E('jouer(30)');V('place 35 s');cout('combat')
    aller(E,'parvis');E('jouer(2)');V('parvis');cout('parvis')
    for i in range(120):
        E('jouer(.25)')
        if E('!!G.heros.juche'):E('jouer(1.6)');V('épaules');break
    planche(R,3,'out/rq.jpg');print(len(R),g.err)
