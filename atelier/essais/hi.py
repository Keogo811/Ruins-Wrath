# hi.py : la défaite dans l'ouverture ne bloque pas le récit, et Entrée passe une scène de duel
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',480,270);E=g.evaluate
    print(E('''async()=>{const O=[];await G.histoire();const r=G.recit;r.demarrer();let n=0;while((r.cine||!G.EN.some(q=>q.vivant))&&n++<6000){if(r.cine&&n%60==0)r.passer();G.pas(1/60)}const h=G.heros,k=G.EN.find(q=>q.vivant);O.push(n,!!k);let u=0;while((h.etat!='libre'||r.cine||!k.vivant)&&u++<900)G.pas(1/60);h.inv=0;h.garde=null;h.tesq=9;h.tsaut=9;h.pv=1;G.J.subir(k,{l:0,port:9,sur:true,deg:50,recul:.2,dir:k.avant()});O.push(h.vivant,!!G.J.sc.en,h.etat);let t=0;while(!h.vivant&&t<8){G.pas(1/60);t+=1/60}O.push('reprise '+t.toFixed(1),h.etat,h.pv,!!G.J.sc.en,document.body.className);for(let i=0;i<60;i++)G.pas(1/60);O.push(isFinite(h.pos.x));
     await G.choisir('brother','kitsune');const R=G.troupe.x[0];n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();G.J.sc.lancer('verrou',R);for(let i=0;i<20;i++)G.pas(1/60);G.J.sc.passer();O.push('passée',!!G.J.sc.en,h===G.heros,G.heros.etat,R.etat,document.body.className);
     const c=performance.now();for(let i=0;i<60;i++)G.J.creuser(new G.heros.pos.constructor(Math.random()*20-10,0,Math.random()*20-10),1);O.push('60 cratères '+(performance.now()-c).toFixed(1)+' ms');return O}'''),g.err)
