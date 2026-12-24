# parcours au hasard, contournement des murs par les ennemis, combat en hauteur
from essai import *
with sync_playwright() as p:
    for n in (sys.argv[1:] or ['brother','kitsune','cuman']):
        g=ouvrir(p,n,480,340);E=g.evaluate
        print(n,E('''()=>{let s=7;const R=()=>(s=(s*16807)%2147483647)/2147483647;const h=G.heros,B=G.J.monde.boites,C={},P=[];let faux=0,dedans=0,saut=0,ymin=9,pv=h.pos.clone(),bloc=0,ch=0;h.pos.set(0,0,-4);const K=['KeyW'];
          for(let i=0;i<60*240;i++){if(i%(12+(R()*50|0))==0){G.J.camCap+= (R()-.5)*2.4;if(Math.hypot(h.pos.x,h.pos.z)>27)G.J.camCap=Math.atan2(-h.pos.x,-h.pos.z);G.e.bas.clear();if(R()<.93)G.e.bas.add('KeyW');if(R()<.8)G.e.bas.add('ShiftLeft');if(R()<.6)cmd('saut');else if(R()<.2)cmd('esquive',{dir:[0,1]});else if(R()<.15)cmd('coup');else if(R()<.12)cmd('special');G.e.tir=R()<.2}
           h.pv=100;if(i%1500==0)G.vagueA([4,6,9,7][i/1500%4]);pv.copy(h.pos);G.pas(1/60);const e=h.mur?h.mur.q:h.juche?'juché':h.air?'air':h.etat;C[e]=(C[e]||0)+1;const p=h.pos;if(!isFinite(p.x+p.y+p.z)||!isFinite(G.cam.position.x))faux++;ymin=Math.min(ymin,p.y);const d=p.distanceTo(pv);if(d>.75){saut++;if(P.length<6)P.push([e,+d.toFixed(2)])}
           for(const b of B)if(p.x>b.x0+.02&&p.x<b.x1-.02&&p.z>b.z0+.02&&p.z<b.z1-.02&&p.y<b.h-.5&&!h.mur&&h.etat!='exec'){dedans++;if(P.length<9)P.push(['dedans',e,b.i,+p.y.toFixed(1)])}}
          return JSON.stringify({C,faux,dedans,saut,ymin,P})}'''),g.err)
        # l'ennemi est derrière un mur : au bout de combien de temps arrive-t-il au contact ?
        for c in 'sfto' if n=='brother' else '':
            print('   contourne',c,E('''(c)=>{const h=G.heros;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.peur=0}h.raz();G.e.bas.clear();G.e.tir=false;h.pos.set(9.6,0,-3.5);const q=G.naitre(c,14.6,-3.5,false);q.naissance=9;let t=0;for(;t<12;t+=1/60){h.inv=9;G.pas(1/60);if(q.pos.distanceTo(h.pos)<(c=='t'?1:2.4)||c=='t'&&q.voit&&q.pos.x<14)break}return [+t.toFixed(1),q.pos.toArray().map(x=>+x.toFixed(1))]}''',c))
            print('   joueur perché',c,E('''(c)=>{const h=G.heros;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}h.raz();h.pos.set(11.2,4.2,-3.5);h.pv=100;const q=G.naitre(c,16,-3.5,false);q.naissance=9;let n=0,m=100;for(let t=0;t<14;t+=1/60){G.pas(1/60);if(h.pv<m){n++;m=h.pv}}return ['coups reçus',n,'y',h.pos.y,q.pos.toArray().map(x=>+x.toFixed(1))]}''',c))
        g.close()
