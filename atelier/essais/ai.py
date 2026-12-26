# ai.py perso secondes : le joueur saute, double-saute, frappe et esquive au hasard contre le Champion ; relève chaque fois qu'il reste suspendu
from essai import *
n,sec=sys.argv[1],float(sys.argv[2])
with sync_playwright() as p:
    g=ouvrir(p,n,480,270);E=g.evaluate
    print("\n".join(E('''async([n,sec])=>{G.difficulte('normale');await G.choisir(n);G.vagueA(9);const h=G.heros,J=G.J,L=new Map(),A=[];let s=0,y0=0,t=0,vies=0,air=0,max=0;const cle=()=>[h.etat,'air '+h.air,'tremp '+(h.tremp>0),'mur '+(h.mur?.q||'-'),'scene '+(J.sc.en?.type||'-'),'ex '+(h.ex&&h.etat=='exec'?(h.ex.contre?'contre':'exec'):'-'),h.act?.clip?.titre||(h.act?.rouge?'rouge':'')].join(' ');
     while(t<sec){const k=G.EN.find(q=>q.type=='champion'&&q.vivant);if(h.pv<40)h.pv=100;if(!h.vivant){J.sc.finMort();h.vivant=true;h.etat='libre';h.pv=100}h.fureur=Math.max(h.fureur,40);
      if(k){if(k.pv<k.pv0*.2)k.pv=k.pv0;J.camCap=Math.atan2(k.pos.x-h.pos.x,k.pos.z-h.pos.z);const D=k.pos.distanceTo(h.pos);G.e.bas.clear();if(D>2.6)G.e.bas.add('KeyW');const x=Math.random();if(x<.05)cmd('saut');else if(x<.10)cmd('coup');else if(x<.115)cmd('special');else if(x<.13)cmd('esquive',{dir:[[0,1],[1,0],[-1,0],[0,-1]][Math.random()*4|0]});else if(k.menace!==null&&k.menace<.25&&x<.5)cmd('coup')}
      G.pas(1/60);t+=1/60;const sol=J.monde.sol(h.pos.x,h.pos.z,h.pos.y),haut=h.pos.y-sol>.25;if(haut)air+=1/60;if(haut&&Math.abs(h.pos.y-y0)<.012&&!J.sc.en){s+=1/60;max=Math.max(max,s);if(s>.12){const c=cle();L.set(c,(L.get(c)||0)+1/60)}}else s=0;y0=h.pos.y}
     return['en l air '+air.toFixed(1)+' s, suspendu max '+max.toFixed(2)+' s',...[...L].sort((a,b)=>b[1]-a[1]).slice(0,12).map(([k,v])=>v.toFixed(2)+' s  '+k)]}''',[n,sec])));print(g.err)
