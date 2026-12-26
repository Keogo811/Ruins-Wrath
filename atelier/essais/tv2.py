# la Traversée jouée par un robot : python tv2.py combattant réflexe secondes [dif] [pactes imposés,…]
from essai import *
n,ref,tmax=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);dif=sys.argv[4] if len(sys.argv)>4 else 'normale';imp=sys.argv[5].split(',') if len(sys.argv)>5 else []
import time
with sync_playwright() as p:
    g=ouvrir(p,n,330,330);E=g.evaluate;E("async([n,d])=>{G.difficulte(d);await G.choisir(n,null,true);document.getElementById('hud').hidden=false;document.getElementById('pause').hidden=true}",[n,dif])
    E('''([ref,imp])=>{let t=0,clic=0,vu=new Map(),w=0,mx=0,tr=0;window.L=[];window.jouer=s=>{const N=s*60|0;for(let i=0;i<N;i++){if(!document.getElementById('bilan').hidden)return'fin';const P=document.getElementById('pactes');if(!P.hidden){return'pacte'}
      if(imp.length&&G.J.style.run&&G.bilan().vague>=1){import('/jeu/src/style.js').then(m=>{for(const id of imp)G.J.style.prendre(m.PACTES.find(q=>q.id==id))});imp=[];return}
      const h=G.heros,J=G.J;const a=performance.now();G.pas(1/60);const d=performance.now()-a;if(d>mx&&t>4)mx=d;t+=1/60;const v=G.bilan().vague;if(v!=w){w=v;tr=t}if(t-tr>100){L.push('BLOQUE '+w+' '+h.etat+' '+G.EN.filter(q=>q.vivant).map(q=>[q.type,q.etat,q.mo,q.pos.toArray().map(x=>x.toFixed(1))].join()).join(' ; '));return'fin'}
      if(!isFinite(h.pos.x)){L.push('NaN');return'fin'}
      let b=null,bd=99;for(const q of G.EN)if(q.vivant&&!q.absente&&!q.allie){const d=Math.hypot(q.pos.x-h.pos.x,q.pos.z-h.pos.z)-(q.rayon||0);if(d<bd){bd=d;b=q}const m=q.menace;if(m!==null&&m<q.fen&&!vu.get(q)){vu.set(q,1);if(Math.random()<ref){q.reac=t+.10+Math.random()*.1;clic=Math.max(clic,.3)}}if(m===null)vu.delete(q);if(q.reac&&t>q.reac){q.reac=0;if(q.menace!==null){q.rouge||Math.random()<.4?cmd('esquive',{dir:[Math.random()<.5?1:-1,0]}):cmd('coup');clic=.3}}}
      G.e.bas.clear();G.e.tir=false;if(b){const c=J.monde.chemin?.(h.pos,b.pos);if(b.etat=='eclats'||b.hy>1.5){const p=b.os('head'),k=G.cam.position;let d=(Math.atan2(p.x-k.x,p.z-k.z)-J.camCap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;J.camCap+=d*.3;J.pente+=(Math.atan2(p.y-k.y,Math.hypot(p.x-k.x,p.z-k.z))-J.pente)*.3;if(Math.abs(d)<.06)G.e.tir=true}else{J.camCap=c?c.cap:Math.atan2(b.pos.x-h.pos.x,b.pos.z-h.pos.z);J.pente=-.06}if(bd>2){G.e.bas.add('KeyW');if(bd>5)G.e.bas.add('ShiftLeft')}}clic-=1/60;if(clic<0&&(bd<3.8||h.contre>0)){cmd(J.faible(h.pos)||h.fureur>66?'special':'coup');clic=.25}}window.MX=mx;return t}}''',[ref,imp])
    if len(sys.argv)>6:E('v=>G.vagueA(v)',int(sys.argv[6]))
    t0=time.time();x=0
    while time.time()-t0<tmax:
        x=E('jouer(10)')
        if len(sys.argv)>6:print(E('[G.J.maree.vivant,G.J.maree.O?.length,G.J.maree.reste,G.J.maree.etat,G.heros.pos.toArray().map(x=>x.toFixed(1)).join(),G.J.maree.pos.toArray().map(x=>x.toFixed(1)).join(),G.heros.pv|0].join(" ")'))
        if x=='fin' or len(g.err)>2:break
        if x=='pacte':g.wait_for_timeout(420);E("()=>{const bs=[...document.querySelectorAll('#pactes button')],q=bs[Math.random()*bs.length|0];L.push(G.bilan().vague+':'+q.querySelector('b').textContent+' '+G.J.style.s.touche+'c');q.click();G.pauser()}")
    print(n,ref,dif,x,E("JSON.stringify([L.slice(-24),G.bilan(),G.J.style.note(),G.J.style.s,Math.round(MX),Object.keys(P_?.d?.f||{})])".replace("P_?.d?.f","(window.P||{}).x")),g.err[:3]);g.screenshot(path='out/tv2.png');g.context.browser.close()
