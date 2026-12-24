# toutes les scènes de Brother : point le plus bas du corps, tête sous le bassin, hors gestes qui le veulent
from rq import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',420,340);E=g.evaluate
    print(E('''async()=>{const{ARTS}=await import('/jeu/src/arts.js'),{lire}=await import('/jeu/src/corps.js'),{locale}=await import('/jeu/src/poses.js');const h=G.heros,O=[];const OS=['head','spine01','spine03','root','foot_L','foot_R','lowerleg01_L','lowerleg01_R'];
     h.raz();h.piv.rotation.set(0,0,0);h.piv.position.y=h.hh;for(const q in ARTS.brother)for(const c of ARTS.brother[q]){let bas=9,tb=0,inv=0,n=0;for(let i=0;i<3;i++)h.afficher(locale(lire(c,0)).p,.05);for(let t=0;t<c.dur;t+=1/60){h.afficher(locale(lire(c,t)).p,1/60);const y={};for(const o of OS){y[o]=h.os(o).y-h.pos.y;if(y[o]<bas){bas=y[o];tb=t}}if(y.head<y.root)inv++;n++}O.push([q,c.titre,'bas',bas.toFixed(2),'à',tb.toFixed(2),inv?'tête en bas '+(inv/60).toFixed(2)+'s':''].join(' '))}return O.join('\\n')}'''))
