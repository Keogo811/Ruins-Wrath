// Le style : un rang qui monte quand on varie, qui tombe quand on est touché. Les chiffres du combat, les notes de chapitre, et les pactes de la traversée.
import{son}from'./sons.js';import{progres}from'./progres.js';
const cl=(x,a,b)=>Math.max(a,Math.min(b,x)),SEUIL=[0,30,80,150,235,335,450],MAX=510,PERTE=[3,5,8,12,16,21,27];
export const LETTRES=['','D','C','B','A','S','W'];
// ---------------------------------------------------------------- les pactes : un don, un prix
const P0=()=>({deg:1,tir:1,subi:1,pvmax:100,vit:1,v:1,epv:1,jet:0,soin:1,fur:1,peril:0,dore:0,lent:1,fen:1,foule:1,peur:1,geant:1,rage:1,mort:0,charge:0,echo:0,domino:0,vies:0,rouge:0,roi:0,sansTir:0,or:0,arme:0});
export const PACTES=[
 {id:'verre',en:['Glass','You strike twice as hard','Never above 45 health'],fr:['Verre','Tu frappes deux fois plus fort','Jamais plus de 45 de vie'],f:p=>{p.deg*=2;p.pvmax=Math.min(p.pvmax,45)}},
 {id:'derniere',en:['Last bullet','One bullet, eight times the damage','One bullet'],fr:['Dernière balle','Une balle, huit fois plus forte','Une seule balle'],f:p=>{p.tir*=8;p.charge=1},non:['lame']},
 {id:'lame',en:['Bare steel','Blade and fists hit 45% harder','Your gun goes silent'],fr:['Lame nue','La lame et les poings frappent 45 % plus fort','Ton arme se tait'],f:p=>{p.deg*=1.45;p.sansTir=1},non:['derniere']},
 {id:'echo',en:['Aftershock','Each execution sends out a shockwave','Executions heal half as much'],fr:['Réplique','Chaque exécution lâche une onde de choc','Les exécutions soignent deux fois moins'],f:p=>{p.echo=1;p.soin*=.5}},
 {id:'domino',en:['Dominoes','What you break bursts and breaks the next one','They come in greater numbers'],fr:['Dominos','Ce que tu brises éclate et brise le suivant','Ils viennent plus nombreux'],f:p=>{p.domino=1;p.foule*=1.4}},
 {id:'hate',en:['Haste','You move and strike 14% faster','So do they'],fr:['Hâte','Tu bouges et frappes 14 % plus vite','Eux aussi'],f:p=>{p.vit*=1.14;p.v*=1.14}},
 {id:'plaie',en:['Open wound','Below 40 health, you hit 90% harder','You are healed by a third less'],fr:['Plaie ouverte','Sous 40 de vie, tu frappes 90 % plus fort','Tu es soigné d’un tiers en moins'],f:p=>{p.rage*=1.9;p.soin*=.66}},
 {id:'survie',en:['One more breath','Death lets go of you once','Every blow taken hurts 15% more'],fr:['Encore un souffle','La mort te relâche une fois','Chaque coup reçu fait 15 % plus mal'],f:p=>{p.vies++;p.subi*=1.15},encore:1},
 {id:'rouge',en:['Red dance','Dodging a red circle fills a notch of fury','Red circles everywhere'],fr:['Danse rouge','Esquiver un cercle rouge remplit un cran de fureur','Des cercles rouges partout'],f:p=>{p.rouge=1;p.peril+=.5}},
 {id:'dore',en:['Golden guests','A golden enemy broken gives all your fury back','Two more golden ones per wave'],fr:['Invités dorés','Un ennemi doré brisé te rend toute ta fureur','Deux dorés de plus par vague'],f:p=>{p.or=1;p.dore+=2}},
 {id:'epouvante',en:['Dread','Fear rises twice as fast','They have 25% more health'],fr:['Épouvante','La peur monte deux fois plus vite','Ils ont 25 % de vie en plus'],f:p=>{p.peur*=2;p.epv*=1.25}},
 {id:'geants',en:['Stonecutter','Double damage to giants','A giant joins every other wave'],fr:['Tailleur de pierre','Dégâts doublés sur les géants','Un géant se joint à une vague sur deux'],f:p=>{p.geant*=2;p.roi=Math.max(p.roi,1)}},
 {id:'temps',en:['Slow second','Time stretches twice as long after a perfect dodge','The yellow comes 15% later'],fr:['Seconde lente','Le temps s’étire deux fois plus après une esquive parfaite','Le jaune vient 15 % plus tard'],f:p=>{p.lent*=2;p.fen*=.85}},
 {id:'sang',en:['Tithe','Every kill gives 5 health back','One more attacker at a time'],fr:['Dîme','Chaque mise à mort rend 5 de vie','Un attaquant de plus à la fois'],f:p=>{p.mort+=5;p.jet+=1},encore:1},
 {id:'colere',en:['Short fuse','Fury fills 60% faster','They hit 12% harder'],fr:['Mèche courte','La fureur monte 60 % plus vite','Ils frappent 12 % plus fort'],f:p=>{p.fur*=1.6;p.subi*=1.12},encore:1},
 {id:'champion',en:['Invitation','You strike 25% harder from now on','The Champion comes next'],fr:['Invitation','Tu frappes 25 % plus fort, pour de bon','Le Champion arrive tout de suite'],f:(p,s)=>{p.deg*=1.25;s.invite=1},encore:1}];
/** o : heros(), vague(), rec(), ennemis, base. */
export function creerStyle(J,ui,o){
 let pts=0,rang=0,tenu=0,H_=[],pause=0,aff='';const neuf=()=>({coups:0,exec:0,contres:0,parades:0,esquives:0,tues:0,degats:0,morts:0,serie:0,rang:0,tc:0,int:0,t:0,score:0,touche:0}),S={s:neuf(),run:null,vies:0,
  get rang(){return rang},get pts(){return pts},
  /** cle : ce qui a été fait ; v : ce que ça vaut quand c'est inattendu. */
  add(cle,v){if(J.ecole)return;const n=H_.reduce((a,k)=>a+(k===cle?1:0),0),f=Math.max(.10,1-.30*n);H_.push(cle);if(H_.length>8)H_.shift();pts=Math.min(MAX,pts+v*f);tenu=1.3;S.s.score+=v*f*(1+.25*rang)*(S.run?1+.12*S.run.p.length:1)},
  coup(h,gros,q){S.s.coups++;const a=h?.act;S.add(q||(a?(a.clip?.titre||'')+(a.rouge?'r':'')+(h.air?'v':''):h?.etat||'x'),gros?6:3.4)},
  geste(q,titre){const s=S.s;if(q=='exec'){s.exec++;S.add('exec'+(s.exec%2),20);progres.exec(J.heros.nom,titre)}else if(q=='contre'){s.contres++;S.add('contre',18)}else if(q=='parade'){s.parades++;S.add('p',13);progres.plus('parades')}else if(q=='esquive'){s.esquives++;S.add('d',12);progres.plus('esquives')}else if(q=='duo'){S.add('duo',32);progres.plus('duo')}},
  touche(n){S.s.degats+=n;S.s.touche++;pts=Math.max(0,pts*.55-14);tenu=0;if(S.run)S.run.intact=0},
  tue(k){S.s.tues++;S.add('t'+k.type,k.geant?30:7);progres.plus('tues');if(k.geant)progres.plus('geants');if(k.type=='champion')progres.plus('champion')},
  serie(n){if(n>S.s.serie){S.s.serie=n;progres.max('serie',n)}},
  maj(dt){const r=o.rec(),off=J.ecole||r&&!r.libre||r?.cine;if(off){if(aff!=='x'){aff='x';ui.rang(0,0)}return}const viv=J.ennemis.some(q=>q.vivant&&!q.absente&&!q.allie),h=o.heros();S.s.t+=dt;if(viv){S.s.tc+=dt;S.s.int+=rang*dt}if((tenu-=dt)<0&&h.etat!='exec')pts=Math.max(0,pts-(viv?PERTE[rang]:PERTE[rang]*.45)*dt);
   let n=0;while(n<6&&pts>=SEUIL[n+1])n++;/* on ne perd un rang qu'une fois bien descendu */if(n<rang&&pts>SEUIL[rang]-9)n=rang;if(n!=rang){const haut=n>rang;rang=n;if(n>S.s.rang){S.s.rang=n;progres.max('rang',n)}if(haut){son('parfait',{v:.16+.07*n,h:.8+.09*n});h.fureur=Math.min(100,h.fureur+3+n);if(n==6){son('geant',{v:.5,h:1.5});J.enc=.05}}}
   const k=rang>=6?1:cl((pts-SEUIL[rang])/(SEUIL[rang+1]-SEUIL[rang]),0,1);const a=rang+'/'+(k*40|0);if(a!==aff){aff=a;ui.rang(rang,k)}
   if(h.pv>J.P.pvmax)h.pv=J.P.pvmax;pause-=dt;if(pause<0){pause=.5;progres.verifier(ui)}},
  /** Ce que le rang apporte : un peu de force, pour qui sait le tenir. */get force(){return rang>=6?1.22:rang>=5?1.10:1},
  /** La note d'un passage : le rang tenu en moyenne, moins ce qu'on a encaissé. */
  note(s=S.s){const m=s.tc>1?s.int/s.tc:0;return cl(Math.round(m*1.2+.6+(s.touche?0:.8)-s.degats/(90+s.tc*1.6)-s.morts*.7),1,6)},
  remettre(){pts=0;rang=0;H_=[];S.s=neuf();aff=''},
  // ---- la traversée : une vie, un pacte toutes les deux vagues
  partir(){S.run={p:[],intact:1,vu:0,debut:Date.now()};S.vies=0;S.invite=0;J.P=P0();S.remettre()},
  finir(){S.run=null;J.P=P0()},
  proposer(){const L=PACTES.filter(q=>(q.encore||!S.run.p.includes(q.id))&&!q.non?.some(n=>S.run.p.includes(n))),R=[];while(R.length<3&&L.length)R.push(L.splice(Math.random()*L.length|0,1)[0]);return R},
  prendre(q){S.run.p.push(q.id);q.f(J.P,S);S.vies=J.P.vies-(S.run.morts||0);progres.pacte(q.id);J.dif=J.monter(J.base,J.cran);const h=o.heros();h.mun=Math.min(h.mun,J.P.charge||99);h.pv=Math.min(J.P.pvmax,h.pv+25)},
  regler(d){const p=J.P;return{...d,v:d.v*p.v,pv:d.pv*p.epv,jetons:d.jetons+p.jet,soin:d.soin*p.soin,fur:d.fur*p.fur,peril:Math.min(1,d.peril+p.peril),sceau:d.sceau+p.dore,lent:d.lent*p.lent,fen:d.fen*p.fen}},
  /** Encore un souffle : la mort lâche prise. */
  relever(){if(!S.run||S.vies<=0)return false;S.vies--;S.run.morts=(S.run.morts||0)+1;const h=o.heros();h.pv=Math.min(60,J.P.pvmax);h.inv=2;h.fureur=100;return true}};
 J.P=P0();return S}
