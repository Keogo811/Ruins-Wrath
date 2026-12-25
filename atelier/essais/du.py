# du.py : temps pendant lequel le joueur est tenu par une attaque imparable, mené au bout ou enchaîné
from essai import *
with sync_playwright() as p:
  for n in ['brother','kitsune','cuman']:
    g=ouvrir(p,n,480,270);E=g.evaluate
    print(n,E('''async a=>{G.difficulte('facile');await G.choisir(n=a,a=='cuman'?'kitsune':'cuman');const h=G.heros,R=G.troupe.x[0],O=[];let q=0;while(!G.J.entree&&q++<400)G.pas(1/60);G.J.entree?.fin();
     for(let i=0;i<8;i++){for(let j=0;j<30;j++)G.pas(1/60);h.fureur=100;h.pv=999;R.pv=900;R.garde=0;R.etat='marche';R.att=9;R.rouge=false;R.run=null;h.pos.set(0,0,0);R.pos.set(0,0,2);R.hy=0;cmd('special');let t=0,c=0;G.pas(1/60);const ti=h.act?.clip?.titre||h.etat;let libre=null;while(h.act&&t<3){G.pas(1/60);t+=1/60;if(i>3&&!c&&t>.12){c=1;cmd('coup');}if(libre==null&&h.act?.libre)libre=+t.toFixed(2);if((h.act?.clip?.titre||'')!=ti)break}O.push(ti+' '+t.toFixed(2)+(i>3?' suivi':'')+(libre!=null?' libre '+libre:''))}return O}'''.replace('n=a','a'),n),g.err)
