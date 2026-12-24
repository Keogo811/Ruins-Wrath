# corps de Brother : hauteur du bassin et inclinaison ; marche droite sans toucher la souris
from rq import *
with sync_playwright() as p:
    g=recit(p,480,340);E=g.evaluate;E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)')
    E('''()=>{window.mal=[];const h=G.heros,maj=h.afficher.bind(h);h.afficher=(p,dt)=>{maj(p,dt);if(G.recit.cine)return;const r=h.corps.os('root').clone().applyMatrix4(h.int.matrixWorld),t=h.corps.os('head').clone().applyMatrix4(h.int.matrixWorld),by=r.y-h.pos.y,ty=t.y-h.pos.y;const roule=h.etat=='esquive'||h.flip<1||h.mur||h.juche;if(!roule&&(by<.30||ty<by-.05)&&h.vivant){const m=mal[mal.length-1];if(m&&m.e==h.etat+h.mode.replace(/[0-9.]/g,'')&&bot.t-m.t1<.1){m.t1=bot.t;m.n++}else mal.push({t0:+bot.t.toFixed(2),t1:bot.t,e:h.etat+h.mode.replace(/[0-9.]/g,''),by:+by.toFixed(2),ty:+ty.toFixed(2),roule:+h.roule.toFixed(2),piv:+h.piv.position.y.toFixed(2),rx:+h.piv.rotation.x.toFixed(2),n:1})}}}''')
    for n in('reveil','cour','rue','passage','place'):
        aller(E,n,'false' if n=='reveil' else 'true');E('mal.length=0;bot.t=0');E('jouer(%d)'%(14 if n=='reveil' else 22));print(n,E('mal.slice(0,12).map(m=>({...m,t1:+m.t1.toFixed(2)}))'))
    # hasard : roulades, sauts, coups, parades mêlés
    aller(E,'place');E('mal.length=0');E('''()=>{const h=G.heros;for(let i=0;i<60*90;i++){h.pv=100;if(Math.random()<.05)cmd('esquive',{dir:[[0,1],[0,-1],[1,0],[-1,0]][Math.random()*4|0]});if(Math.random()<.03)cmd('saut');if(Math.random()<.08)cmd('coup');if(Math.random()<.02)cmd('special');G.recit.lecon=0;jouer(1/60)}}''');print('hasard',E('mal.length'),E('mal.slice(0,14).map(m=>({...m,t1:+m.t1.toFixed(2)}))'))
    for n in('cour','rue','place','pont'):
        aller(E,n);print('Z droit',n,E('''()=>{const h=G.heros,L=[];for(let i=0;i<150;i++){G.e.bas.clear();G.e.bas.add('KeyW');for(const q of G.EN){q.vivant=false}G.pas(1/60);if(i%30==29)L.push([h.pos.x,h.pos.z,G.J.camCap,h.cap].map(x=>+x.toFixed(2)).join(' '))}return L}'''))
    print(g.err)
