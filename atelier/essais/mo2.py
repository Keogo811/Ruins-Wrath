# toutes les suites, tous les héros, sans image : erreurs et durées
from essai import *
with sync_playwright() as p:
    for he in ['brother','kitsune','cuman']:
        g=ouvrir(p,he,480,270);E=g.evaluate
        E("()=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;G.vagueA(12)}")
        for c in 'TVBSM':
            print(he,c,E("""async c=>{const k0=await G.titans.prendre(c),out=[];const h=G.heros;for(const mode of['mort','vie','mort','vie','mort','vie','chaine','chaine','desc','vif','vif','vif','vif','vif','vif','vif','vif']){for(const q of G.EN){if(q.effacer&&q.vivant)q.effacer();q.vivant=false;q.g.visible=false;if(q.effacer)q.etat='mort'}h.etat='libre';h.pos.set(0,0,-3);G.J.prise=null;const k=G.naitre(c,0,6,false);k.etat='rode';k.att=99;k.capT=Math.PI;av(.15);h.pos.set(0,0,-3);k.sceau=mode=='mort'?0:1;const p0=k.pv;if(mode=='mort'||mode=='vie'){k.etat='faible';k.faible=9;av(.1);k.acheve(h,G.J)}else if(mode=='chaine')k.enchaine(h,G.J);else if(mode=='desc')k.descente(h,G.J);else k.assaut(h,G.J);let t=0,my=0,nan=0;while(h.etat=='exec'&&t<14){k.att=99;h.pv=100;G.pas(1/60);t+=1/60;my=Math.max(my,h.pos.y);if(!(h.pos.x<1e4))nan=1}out.push(mode+':'+t.toFixed(1)+'s h'+my.toFixed(0)+(nan?' NAN':'')+' '+k.etat+(mode.length>4||mode=='vif'||mode=='desc'?' -'+Math.round(p0-k.pv):''))}return out.join(' | ')}""",c),flush=True)
        print(g.err[:3]);g.context.browser.close()
