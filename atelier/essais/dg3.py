# vingt fois le duel, avec des distances et des lenteurs différentes : chaque geste demandé doit compter
from rq import *
with sync_playwright() as p:
    g=recit(p,480,300);E=g.evaluate;E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)');E('G.recit.titre=false')
    print(E('''()=>{const h=G.heros,R=G.recit,O=[];for(let e=0;e<20;e++){R.aller('passage',true);R.su={};const L=[];const zs=52+Math.random()*6;let att=0,a0=null,t=0,su='',tot=0;for(let i=0;i<60*90&&R.E[R.i].k<4;i++){tot=i;G.e.bas.clear();if(h.pos.z<(R.E[R.i].k||R.E[R.i].G[0].vivant?zs:58))G.e.bas.add('KeyW');if(Math.random()<.3&&R.E[R.i].k)G.e.bas.add('KeyS');if(R.att){if(R.att!=a0){a0=R.att;att=Math.random()*1.1}att-=1/60;if(att<0){const d=[[1,0],[-1,0],[0,-1]][Math.random()*3|0];if(R.att=='esquive')cmd('esquive',{dir:d});else cmd('coup');L.push(R.att[0]);att=.6;a0=null}}else a0=null;G.pas(1/60)}
      O.push(L.join('')+' '+JSON.stringify(R.su)+' pv '+Math.round(h.pv)+' '+(tot/60).toFixed(0)+'s')}return O.join('\\n')}'''),g.err)
