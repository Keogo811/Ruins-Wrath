// L'interface, redessinée sur le film quand on la veut : les mêmes jauges que dans le jeu, à la bonne taille.
import{dit}from'./langue.js';
const POL='"Saira Condensed","Arial Narrow",sans-serif';
export function habiller(g,f,W,H){const h=f.h;if(!h||f.pr&&!h.duel&&0)return;const k=H/1080,b=(x,y,w,e,v,c,fond='rgba(10,12,15,.62)')=>{x*=k;y*=k;w*=k;e*=k;const p=(x,y,w,e,c)=>{if(w<=0)return;g.fillStyle=c;g.beginPath();g.moveTo(x+e*.35,y);g.lineTo(x+w+e*.35,y);g.lineTo(x+w,y+e);g.lineTo(x,y+e);g.fill()};p(x,y,w,e,fond);p(x,y,w*Math.max(0,Math.min(1,v)),e,c)},
  t=(s,x,y,q,c='#fff',al='left',gr=600)=>{s=dit(s);g.font=`${gr} ${q*k}px ${POL}`;g.textAlign=al;g.textBaseline='alphabetic';g.fillStyle='rgba(0,0,0,.55)';g.fillText(s,(x+2)*k,(y+2)*k);g.fillStyle=c;g.fillText(s,x*k,y*k)};
 g.save();if(!f.pr){t(h.nom,52,884,40);b(52,900,520,22,h.pv/100,'#f3f1ec');t('Fureur',52,956,27);const u=h.fu/(100/3);for(let i=0;i<3;i++)b(52+i*176,966,168,13,u-i,u-i>=1?'#ffc93c':'#c9962a');t(h.te?'Terreur : tous fuient':'Peur des ennemis',52,1012,27);b(52,1022,520,11,h.te?1:h.pe/100,h.te?'#e0202c':'#b9bec4');
  t(h.re?'Recharge':String(h.mu),1868,984,h.re?52:92,h.mu<4&&!h.re?'#ff5a4a':'#fff','right',800);if(!h.re)for(let i=0;i<10;i++){g.fillStyle=i<h.mu?'#fff':'rgba(255,255,255,.22)';g.save();g.transform(1,0,-.25,1,0,0);g.fillRect((1540+i*18+246)*k,950*k,11*k,36*k);g.restore()}
  if(h.se>1)t(String(h.se),1868,300,110,'#fff','right',800),t('coups',1868,344,36,'#ffc93c','right')}
 if(h.duel){const d=h.duel,x=960;t(d.n,x-24,62,42,'#fff','right');for(let i=0;i<d.m;i++){g.save();g.translate((x+14+i*34)*k,48*k);g.rotate(Math.PI/4);g.fillStyle=i<d.c?'#d3131f':'rgba(255,255,255,.25)';g.fillRect(-10*k,-10*k,20*k,20*k);g.restore()}b(590,82,740,16,d.v,'#d3131f');b(590,102,740,8,d.g,'#ffc93c')}g.restore()}
