from essai import *
import json
with sync_playwright() as p:
    g=ouvrir(p,'brother',480,270)
    print(g.evaluate('''async()=>{const a=await import('/jeu/src/arts.js'),d=await import('/jeu/src/duels.js'),m=await import('/jeu/src/mouvements.js'),i=await import('/jeu/src/imparables.js'),as=await import('/jeu/src/assaut.js'),am=await import('/jeu/src/amples.js'),S=new Set(),vu=new Set();const w=(o,k)=>{if(!o||typeof o!='object'||vu.has(o)||k>7)return;vu.add(o);if(typeof o.titre=='string')S.add(o.titre);for(const x of Object.values(o))w(x,k+1)};for(const M of[a.ARTS,d.DUELS,m.CLIPS,i.ROUGES,as.ASSAUT,am.AMPLES])w(M,0);return[...S].join('|')}'''))
