# tci.py perso vague(index) [n pas] : les civils en jeu, images et journal
from essai import *
n,v=sys.argv[1],int(sys.argv[2]);N=int(sys.argv[3]) if len(sys.argv)>3 else 24;P=sys.argv[4] if len(sys.argv)>4 else '.5';qui=sys.argv[5] if len(sys.argv)>5 else ''
with sync_playwright() as p:
    g=ouvrir(p,n,860,484);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}')
    E('v=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.heros.raz();G.heros.pos.set(0,0,-6);G.J.camCap=0;G.vagueA(v)}',v);E('av(.2)');g.wait_for_timeout(600);R=[]
    E('''([qui])=>{window.SC=(s)=>{const J=G.J,h=G.heros;let t=0;while(t<s){G.pas(1/60);t+=1/60;h.pv=100;G.e.bas.clear();
      if(qui=='civils'){let b=null,bd=99;for(const c of J.civils.vivants){const d=Math.hypot(c.pos.x-h.pos.x,c.pos.z-h.pos.z);if(d<bd){bd=d;b=c}}if(b){J.camCap=Math.atan2(b.pos.x-h.pos.x,b.pos.z-h.pos.z);if(bd>1.5)G.e.bas.add('KeyW');if(bd<2.4&&Math.random()<.12)cmd(Math.random()<.1?'special':'coup')}}
      else if(qui=='mobs'){let b=null,bd=99;for(const q of G.EN){if(!q.vivant||q.allie||q.absente)continue;const d=Math.hypot(q.pos.x-h.pos.x,q.pos.z-h.pos.z);if(d<bd){bd=d;b=q}}if(b){J.camCap=Math.atan2(b.pos.x-h.pos.x,b.pos.z-h.pos.z);if(bd>1.6)G.e.bas.add('KeyW');if(bd<3&&Math.random()<.12)cmd(J.faible(h.pos)?'special':'coup')}}
      else{const c=J.civils.centre();if(c)J.camCap=Math.atan2(c.x-h.pos.x,c.z-h.pos.z)}}}}''',[qui])
    for i in range(N):
        E('s=>SC(s)',float(P));E('G.rendre()');R.append(vue(g,E("JSON.stringify(G.J.civils.bilan)+' viv '+G.J.civils.vivants.length+' en '+G.EN.filter(q=>q.vivant).length+' v'+G.bilan().vague+' '+(G.J.foule.troupes.map(t=>t.etat+(t.allie?' alliée':'')+t.M.length).join())")))
    planche(R,4,f'out/ci_{n}_{v}.jpg');print(E("JSON.stringify(G.J.civils.bilan)"),g.err)
