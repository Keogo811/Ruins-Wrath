// Scènes sur les géants : exécutions, contre par le bras, assaut au sol, descente de la nuque. Le combattant suit un trajet ancré aux os
// du géant et y joue les coups de son propre répertoire. Distances en tailles de statue (le géant les multiplie par son échelle).
import * as T from 'three';import{direct,lire}from'./corps.js';import{GARDES,ENNEMI,M,O,garde}from'./mouvements.js';import{mix,lisse,locale,enLair,plongeon}from'./poses.js';import{composer,APPUIS}from'./choregraphe.js';import{TECHNIQUES}from'./arts.js';import{angle}from'./acteur.js';import{son,parler}from'./sons.js';import{TON}from'./effets.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),PI=Math.PI,D=PI/180,al=(a,b)=>a+(b-a)*Math.random();
const st=o=>direct({...structuredClone(GARDES.statue),...o});
/** Attitudes du géant pendant une scène. */
const GP={genou:t=>direct(ENNEMI.genou(t)),
 crie:t=>{const p=structuredClone(ENNEMI.genou(t));p.b=[-4,0,0];p.t=[-20+Math.sin(t*31)*3,Math.sin(t*23)*4,0];p.h=[-34,Math.sin(t*27)*6,0];p.ml=[.62,.10,.30];p.mr=[.66,.02,.26];return direct(p)},
 incline:t=>{const p=structuredClone(ENNEMI.genou(t));p.t=[44+Math.sin(t*29)*2,0,0];p.h=[34,0,0];p.ml=[.16,-.70,.60];return direct(p)},
 cou:t=>{const p=structuredClone(ENNEMI.genou(t));p.t=[4,10,8];p.h=[-10,18+Math.sin(t*25)*5,26];p.ml=[.10,.02,.46];p.mr=[.16,.06,.44];return direct(p)},
 genoux:t=>st({...APPUIS.genoux,t:[16+Math.sin(t*4)*3,0,0],h:[20,0,0],ml:[.34,-.80,.30],mr:[.34,-.80,.30]}),
 ventre:()=>st({...APPUIS.ventre}),dos:()=>st({...APPUIS.dos}),raide:()=>st({...ENNEMI.genou(0),t:[2,0,0],h:[-6,0,0]}),
 poings:()=>{const p=lire(ENNEMI.frappe,1.0);return locale(p).p}};
// ---------------------------------------------------------------- ce que fait le corps entre deux coups. Renvoie [pose, bascule, vrille]
const cycle=(h,dt,v)=>{const o=O['course'+h.r.ini];h.phase+=dt*Math.min(3,v/h.r.course/o.T);const f=((h.phase%1)+1)%1,p=direct(M['course'+h.r.ini](f*o.T),h.nom=='brother'?'L':'R');p.c=[p.c[0],p.c[1]-h.onde[1](f),p.c[2]];return p};
const bras=(h,p,o)=>{const m=h.nom=='brother'?'l':'r',r={...p};r['m'+m]=o.m;if(o.o)r['o'+m]=direct({de:h.nom,...structuredClone(GARDES[h.nom]),['o'+m]:o.o},h.nom=='brother'?'L':'R')['o'+m];return r};
const gauche=(h,p,m,o)=>({...p,deux:0,ml:m,ol:direct({de:h.nom,...structuredClone(GARDES[h.nom]),ol:o},h.nom=='brother'?'L':'R').ol});
const GESTE={
 plonge:(h,u,dt)=>{const s=Math.sin((h.tg+=dt)*38)*.02;return[gauche(h,{...plongeon(h.nom,true),t:[24,-20,0],h:[-14,6,0]},[-.04+s,.06,.86],[[0,.1,1],[0,1,0]]),.10,0]},arrache:(h,u)=>[gauche(h,{...plongeon(h.nom,false),t:[-14+u*-10,24*u,0]},[.10+.2*u,.10+.4*u,.80-.5*u],[[0,.3,1],[0,1,-.2]]),-.12*u,0],
 montre:(h,u,dt)=>{const p=direct(garde[h.nom](h.tg+=dt),h.nom=='brother'?'L':'R'),k=lisse(Math.min(1,u*2.2));return[gauche(h,{...p,h:[-6*k,8*k,0]},[.10,.10+.42*k,.62],[[0,.5,.85],[-.2,.85,-.5]]),0,0]},serre:(h,u,dt)=>{const p=direct(garde[h.nom](h.tg+=dt),h.nom=='brother'?'L':'R');return[gauche(h,{...p,t:[p.t[0]+8,p.t[1],p.t[2]]},[.06,.46,.56],[[0,.5,.85],[-.2,.85,-.5]]),0,0]},
 course:(h,u,dt,s)=>[cycle(h,dt,9.5),-(s.pente||0)*Math.min(1,u*5),0],saut:(h,u)=>[enLair(h.nom,6-11*u),0,0],salto:(h,u,dt,s)=>[enLair(h.nom,4-7*u),2*PI*lisse(u)*(s.sens||1),0],vrille:(h,u)=>[enLair(h.nom,3-6*u),0,2*PI*lisse(u)],
 leve:h=>[plongeon(h.nom,false),0,0],plante:h=>[plongeon(h.nom,true),0,0],garde:(h,u,dt,s)=>[direct(garde[h.nom](h.tg+=dt),h.nom=='brother'?'L':'R'),0,0],
 // accroché à sa lame plantée, il se laisse descendre
 pend:h=>[bras(h,enLair(h.nom,2),{m:[.02,.80,.34],o:[[0,-.35,.94],[0,.94,.35]]}),-.16,0],
 // d'un trait, au ras de la cible
 trait:h=>[mix(plongeon(h.nom,false),enLair(h.nom,2),.35),.42,0],glisse:h=>{const p=enLair(h.nom,3);return[{...p,c:[0,-.42,0],b:[-34,0,0],t:[10,0,0],pl:[.10,.10,.80,0,-10],pr:[.14,.16,.30,0,30]},0,0]}};
// ---------------------------------------------------------------- scènes. Étape : d durée, p geste, a [os, gauche, haut, devant], arc, cap (0 : même sens que le géant), s coups, g attitude du géant, ev
const SOL=(x,z)=>['sol',x,0,z],COU=['neck01',0,-.06,-.14],POITRINE=['spine01',0,-.24,.27],GENOU=['lowerleg01_L',0,.09,.03];
const EXEC={
 brother:[
  {titre:'La tête d’abord',cam:[[0,38,.95,.42,1],[.9,-34,.60,.95,.35],[1.7,150,.66,1.05,.3],[2.6,205,1.0,.50,.5]],T:[
   {d:.26,p:'course',a:GENOU,arc:.4,cap:180},{d:.30,p:'saut',a:POITRINE,arc:.25,cap:180,g:'crie',gd:.24},{s:['pic','pic'],vit:1.2,cap:180,a:POITRINE,g:'crie'},{d:.42,p:'salto',a:COU,arc:.55,cap:0,g:'incline'},{s:['tir_sol','tir_sol'],vit:1.1,cap:0,a:COU,bas:1},{s:['botte_k'],vit:1.05,cap:0,a:COU,fin:'tete',g:'ventre',gd:.75},{d:.55,p:'salto',a:SOL(0,-1.3),arc:.35,cap:0},{d:.32,p:'garde',a:SOL(0,-1.3),cap:180}],brise:[0,1,-.3]},
  {titre:'Ouvert de haut en bas',cam:[[0,28,1.0,.30,1],[.35,152,1.05,.34,.8],[1.1,168,.62,.95,.25],[2.2,150,.95,.34,.4]],T:[
   {d:.30,p:'glisse',a:SOL(.05,-.70),cap:180},{d:.46,p:'course',pente:1.15,a:COU,arc:-.05,cap:0,g:'incline'},{s:['pic'],vit:1.1,cap:0,a:COU,bas:1},{d:.16,p:'plante',a:COU,cap:0,g:'crie'},{d:.62,p:'pend',a:['sol',0,0,-.36],cap:0,ouvre:1,g:'crie'},{d:.16,p:'plante',a:SOL(0,-.62),cap:0},{d:.55,p:'garde',a:SOL(0,-1.0),cap:180,g:'raide'}],brise:[0,1,0]},
  {titre:'Avale',cam:[[0,-34,.95,.42,1],[.8,30,.62,.95,.3],[1.9,16,1.25,.24,.5]],T:[
   {d:.26,p:'course',a:GENOU,arc:.4,cap:180},{d:.30,p:'saut',a:POITRINE,arc:.22,cap:180,g:'crie',gd:.24},{s:['crosse','crosse_rev'],vit:1.15,cap:180,a:POITRINE,g:'crie'},{d:.26,p:'plante',a:POITRINE,cap:180,grenade:1,g:'crie'},{d:.60,p:'salto',sens:-1,a:SOL(0,1.45),arc:.45,cap:180,g:'cou'},{d:.50,p:'garde',a:SOL(0,1.75),cap:0,g:'cou'}],brise:[0,1.6,0],boum:1}],
 kitsune:[
  {titre:'Cinq traits',cam:[[0,40,1.25,.45,.8],[.5,-20,1.35,.62,.8],[1.0,12,1.15,.20,.35]],T:[
   {d:.11,p:'trait',a:['spine05',-.9,.2,-.7],cap:0,passe:1},{d:.06,p:'leve',a:['spine05',-.9,.2,-.7],cap:40},{d:.11,p:'trait',a:['upperarm01_L',.8,.3,.7],cap:40,passe:1,g:'crie'},{d:.06,p:'leve',a:['upperarm01_L',.8,.3,.7],cap:200},{d:.11,p:'trait',a:['neck01',-.7,.4,-.6],cap:200,passe:1},{d:.06,p:'leve',a:['neck01',-.7,.4,-.6],cap:20},{d:.11,p:'trait',a:['lowerleg01_L',.8,.1,.7],cap:20,passe:1},{d:.06,p:'leve',a:['lowerleg01_L',.8,.1,.7],cap:190},{d:.13,p:'trait',a:SOL(0,-.9),cap:180,passe:1},{d:.10,p:'plante',a:SOL(0,-1.0),cap:180},{d:.14,p:'trait',a:SOL(0,1.15),cap:0,passe:1},{d:.75,p:'garde',a:SOL(0,1.25),cap:0,g:'raide',range:1}],brise:[0,.6,0],plan:[.5,1,.1]},
  {titre:'Du crâne au sol',cam:[[0,30,1.05,.18,1],[.55,-28,1.15,1.05,.3],[1.0,14,1.25,.20,.5]],T:[
   {d:.12,p:'plante',a:SOL(0,.95),cap:180},{d:.52,p:'salto',a:['head',0,.75,.42],arc:.20,cap:180,g:'raide'},{d:.14,p:'leve',a:['head',0,.80,.40],cap:180},{d:.17,p:'plante',a:SOL(0,.60),cap:180,fendre:1,g:'raide'},{d:.75,p:'plante',a:SOL(0,.60),cap:180,g:'raide'}],brise:[0,.3,0],plan:[1,.03,0]},
  {titre:'Le long du bras',cam:[[0,60,.95,.35,1],[.7,-20,.66,.95,.3],[1.6,-128,1.35,.42,.75]],T:[
   {d:.18,p:'saut',a:['wrist_L',0,.08,.04],arc:.35,cap:200},{d:.15,p:'course',pente:.4,a:['lowerarm01_L',0,.09,0],cap:190},{d:.17,p:'course',pente:.5,a:['upperarm01_L',0,.13,0],cap:200,g:'cou'},{s:['tour'],vit:1.15,cap:260,a:['upperarm01_L',-.02,.13,.02],fin:'tete',g:'raide'},{d:.50,p:'vrille',a:SOL(-.2,-1.1),arc:.55,cap:0},{d:.45,p:'garde',a:SOL(-.2,-1.25),cap:180,g:'raide'}],brise:[0,.6,0],plan:[.1,1,.2]}],
 cuman:[
  {titre:'Front contre front',cam:[[0,-40,.95,.40,1],[.6,26,.62,.92,.3],[1.9,-60,1.05,.30,.5]],T:[
   {d:.26,p:'course',a:GENOU,arc:.4,cap:180},{d:.30,p:'saut',a:POITRINE,arc:.2,cap:180,g:'crie',gd:.24},{s:['crochet','garde_poing','tete'],vit:1.15,cap:180,a:POITRINE,g:'cou'},{s:['botte_k'],vit:1.05,cap:180,a:POITRINE,g:'dos',gd:.62},{d:.24,p:'saut',a:['spine03',0,0,.19],arc:.25,cap:180,g:'dos'},{s:['plante'],vit:1,cap:180,a:['spine03',0,0,.19],g:'dos'},{d:.34,p:'garde',a:['spine03',0,0,.19],cap:180,g:'dos'}],brise:[0,1.3,0]},
  {titre:'À terre',cam:[[0,140,1.0,.26,1],[.6,160,.74,.75,.4],[1.6,30,1.05,.40,.45],[2.4,-20,1.15,.26,.4]],T:[
   {d:.20,p:'course',a:SOL(.42,-.55),cap:20},{s:['fauche'],vit:1.05,cap:0,a:SOL(.18,-.72),g:'genoux',gd:.3},{d:.36,p:'course',pente:1.1,a:COU,cap:0,g:'genoux'},{s:['sabre_d','sabre_g'],vit:1.2,cap:0,a:COU,g:'genoux',bas:1},{s:['hache'],vit:1.05,cap:0,a:COU,fin:'tete',g:'ventre',gd:.6},{d:.55,p:'garde',a:['spine03',0,0,-.17],cap:0,g:'ventre'}],brise:[0,1.2,0]},
  {titre:'Cavalier',cam:[[0,-28,.95,.42,1],[.7,24,.66,1.0,.3],[2.0,150,.9,.95,.3],[2.7,200,1.05,.4,.5]],T:[
   {d:.26,p:'course',a:GENOU,arc:.4,cap:180},{d:.38,p:'salto',a:COU,arc:.6,cap:0,g:'cou'},{s:['gifle','gifle_r'],vit:1.2,cap:0,a:COU,g:'cou',bas:1},{s:['taille'],vit:1.05,cap:0,a:COU,bas:1,g:'crie'},{d:.18,p:'leve',a:['neck01',0,.18,-.12],cap:0},{s:['plante'],vit:1.05,cap:0,a:COU,fin:'tete',g:'dos',gd:.7},{d:.50,p:'salto',sens:-1,a:SOL(0,1.2),arc:.4,cap:180,g:'dos'},{d:.30,p:'garde',a:SOL(0,1.2),cap:0,g:'dos'}],brise:[0,1.2,0]}]};
/** La Grappe : on va chercher la braise dans sa poitrine, à la main. */
const CG=[[0,34,.95,.40,1],[.6,-34,.47,.74,.12],[1.40,4,.46,.80,.08],[1.75,8,.62,.72,.15],[2.35,24,1.06,.17,.30],[3.1,14,.98,.13,.22]],coeur=(titre,s1,s2)=>({titre,cam:CG,T:[{d:.26,p:'course',a:GENOU,arc:.4,cap:180},{d:.30,p:'saut',a:POITRINE,arc:.22,cap:180,g:'crie',gd:.24},{s:s1,vit:1.15,cap:180,a:POITRINE,g:'crie'},{d:.46,p:'plonge',a:POITRINE,cap:180,g:'crie',fouille:1},{d:.16,p:'arrache',a:POITRINE,cap:180,coeur:1,g:'crie'},{d:.62,p:'salto',sens:-1,a:SOL(0,1.30),arc:.45,cap:180,g:'genoux',gd:.5},{d:.70,p:'montre',a:SOL(0,1.32),cap:180,g:'genoux'},{d:.12,p:'serre',a:SOL(0,1.32),cap:180,broie:1,g:'raide'}],brise:[0,1.8,0]});
const GRAPPE={brother:[coeur('Arrache-cœur',['pic','pic'])],kitsune:[coeur('Le cœur cueilli',['kesa','kesa_d'])],cuman:[coeur('Il est à moi',['taille','tete'])]};
/** Contre : le géant a planté ses poings, son bras devient un chemin jusqu'à son visage. */
const FACE=['upperarm01_R',.05,.13,.06],BRAS=[{d:.13,p:'saut',a:['wrist_R',0,.08,.02],arc:.25,cap:170,g:'poings',gd:.10},{d:.15,p:'course',pente:.5,a:['lowerarm01_R',0,.09,0],cap:180,g:'poings'},{d:.17,p:'course',pente:.6,a:['upperarm01_R',0,.13,0],cap:170,g:'poings'}];
const RETOUR=[{d:.26,p:'saut',a:['neck01',0,.02,-.10],arc:.20,cap:0,g:'cou'}],CC=[[0,-62,.85,.34,1],[.45,-36,.62,.80,.4],[1.1,-150,.72,1.0,.3]];
const cb=(titre,s)=>({titre,contre:1,fini:'nuque',degats:150,cam:CC,T:[...BRAS,{s,vit:1.25,cap:110,a:FACE,g:'cou'},...RETOUR]});
const CONTRE={brother:[cb('Remonte la manche',['estoc','pic']),cb('Entre les yeux',['crosse','tir_tete'])],kitsune:[cb('Pont de pierre',['yoko','kesa_d']),cb('Fil du bras',['kiriage','men'])],cuman:[cb('Main tendue',['sabre_d','tete']),cb('De près',['crochet','garde_poing'])]};
/** Depuis la nuque, un cran de fureur : le dos s'ouvre de haut en bas. */
const DC=[[0,160,.72,.95,.35],[.5,150,1.0,.42,.5]],DESCENTE={brother:{titre:'Fermeture éclair',degats:210,cam:DC,T:[{s:['pic'],vit:1.3,cap:0,a:COU,bas:1},{d:.55,p:'pend',a:SOL(0,-.40),cap:0,ouvre:1,g:'crie'},{d:.22,p:'plante',a:SOL(0,-.70),cap:0,g:'crie'}]},
 kitsune:{titre:'Cascade',degats:210,cam:DC,T:[{d:.34,p:'salto',a:['head',0,.70,-.45],arc:.1,cap:0,g:'incline'},{d:.09,p:'leve',a:['head',0,.72,-.45],cap:0},{d:.15,p:'plante',a:SOL(0,-.62),cap:0,fendre:1,g:'crie'},{d:.26,p:'plante',a:SOL(0,-.62),cap:0,g:'crie'}]},
 cuman:{titre:'Descente au sabre',degats:210,cam:DC,T:[{s:['gifle_r','tete'],vit:1.35,cap:0,a:COU,bas:1,g:'incline'},{d:.50,p:'pend',a:SOL(0,-.40),cap:0,ouvre:1,g:'crie'},{d:.20,p:'plante',a:SOL(0,-.72),cap:0,g:'crie'}]}};
/** Élan vers un géant : il prend appui sur sa jambe, frappe à hauteur du ventre et repart d'un salto. */
const ap=(titre,s)=>({titre,vif:1,degats:70,T:[{d:.15,p:'course',a:['lowerleg01_R',0,.02,.17],arc:.15,cap:180},{d:.12,p:'course',pente:.8,a:['spine05',0,-.10,.27],cap:180},{s,vit:1.35,cap:180,a:['spine05',0,-.10,.27]},{d:.36,p:'salto',sens:-1,a:SOL(0,.95),arc:.35,cap:180}]});
const ASSAUT={brother:[ap('À l’abordage',['estoc','botte_k']),ap('Sous les côtes',['rafale'])],kitsune:[ap('Écume',['kiriage','kiriage_d']),ap('Vague',['tour'])],cuman:[ap('Coup d’éperon',['crochet','botte_k']),ap('En travers',['sabre_d','retourne'])]};
/** Coups donnés debout sur les épaules, dans l'ordre. */
export const NUQUE={brother:[['pic'],['couteau_nuque'],['crosse','tir_sol'],['pic','pic']],kitsune:[['estoc_sol'],['kesa','kesa_d'],['men'],['tour']],cuman:[['plante'],['gifle','gifle_r'],['taille'],['garde_poing','tete']]};
const cache={};/** Suite de coups du répertoire, prête à jouer. */
export const suite=(n,S)=>cache[n+S.join()]??=composer(n,TECHNIQUES[n],S,{genre:'combo',seul:true});
const tour={},tirer=(n,q,L)=>{const k=n+q,o=tour[k]??={l:[],d:-1};if(!o.l.length)o.l=L.map((_,i)=>i).sort(()=>Math.random()-.5);if(o.l[0]===o.d&&o.l.length>1)o.l.push(o.l.shift());return L[o.d=o.l.shift()]};
export const REPERTOIRE={GRAPPE,EXEC,CONTRE,DESCENTE,ASSAUT};
// ---------------------------------------------------------------- lecture
const coin=(e,a,o=V())=>{const[k,x,y,z]=a,E=e.ech,c=Math.cos(e.cap),s=Math.sin(e.cap);k=='sol'?o.copy(e.pos):e.os(k,o);const q=V(x,y,z);/* sur le tronc, l'ancre suit l'inclinaison de l'os ; ailleurs, le haut reste le haut */if(/^(spine|neck|head)/.test(k))q.applyQuaternion(e.corps.W[k]);const X=q.x*E,Z=q.z*E;o.x+=X*c+Z*s;o.z+=-X*s+Z*c;o.y=k=='sol'?e.pos.y:o.y+q.y*E;return o};
/** Lance une scène. genre : exec, contre, descente, assaut ; n : force un choix. */
export function jouerGeant(h,e,J,genre,n){const sc=typeof genre=='object'?genre:genre=='exec'&&e.type=='grappe'&&(n===undefined&&h.choixG===undefined)&&(e.coeurN=(e.coeurN||0)+1)%3!=0?GRAPPE[h.nom][0]:genre=='descente'?DESCENTE[h.nom]:(n??=h.choixG)!==undefined?{exec:EXEC,contre:CONTRE,assaut:ASSAUT}[genre][h.nom][n]:tirer(h.nom,genre,{exec:EXEC,contre:CONTRE,assaut:ASSAUT}[genre][h.nom]);
 if(h.juche){h.juche.k.monte=null;h.juche=null}h.mur=null;h.garde=null;h.act=null;h.contre=0;h.roule=0;h.flip=1;h.tremp=0;h.imp.set(0,0,0);h.vy=0;h.air=false;h.etat='exec';h.inv=99;h.contreVif=true;
 h.ex={e,clip:{reel:1,ev:[],V:null},t:0,cap:h.cap,geant:sc,contre:!!sc.contre,i:-1,u:0,vu:0,T:0,de:h.pos.clone(),gt:0,g0:e.der,gn:null,gk:1,dg:0};if(!sc.vif){e.surprendre?.();e.lache?.();e.scene=true;e.etat='exec';e.fk=1;e.monte=null;for(const m of e.marques)m.visible=false}
 J.nommer(genre=='exec'?'Exécution':'Attaque sur géant',sc);if(genre=='exec'){J.execDebut(h);J.enc=.12}son('lame');suivant(h,J);return sc}
function suivant(h,J){const x=h.ex,s=x.geant.T[++x.i];if(!s)return false;x.s=s;x.u=0;x.vu=0;x.de=h.pos.clone();x.c0=h.cap;x.ouv=0;x.c=s.s?suite(h.nom,s.s):null;x.d=s.s?(x.c.seg[x.c.seg.length-1][1]+.05)/s.vit:s.d;
 if(s.g&&s.g!==x.gn){x.g0=x.e.der;x.gn=s.g;x.gk=0;x.gd=s.gd||.22}h.passer('g'+J.n++,s.s?.08:.09);if(s.p=='course'||s.p=='saut')son('pas',{v:1.3});if(s.p=='salto'||s.p=='vrille'){son('saut');parler('effort',{p:1,c:.3,cd:1.2})}if(s.passe){son('lame');h.tr.h=[]}if(s.range)son('recharge',{v:.5,h:.8});return true}
/** Impact sur la pierre géante : tout est plus gros qu'au sol. */
function impact(h,J,q,z,d,f,lame){const x=h.ex,e=x.e,l=h.lame(),p=q=='tir'?coin(e,['neck01',0,.08,0]):lame&&l?l[1]:h.os(h.nom=='brother'?'wrist_R':'wrist_L').lerp(e.os('spine01'),.12);const g=q=='gros'||f>1.2;if(q=='tir'){const o=h.canon();if(o){J.fx.tir(o.p,p);J.fx.eclat(o.p.clone().addScaledVector(o.d,.1),.6,J.ton,.07)}son('tir')}else son(g?'gros':'coup');
 e.corps.choc(z,d,.55*f);J.fx.eclat(p,g?1.5:1.0,J.ton);J.fx.debris(p,V(0,2,0).addScaledVector(h.avant(V()),-2.5),g?24:14,.03,.12,2.4,2);J.part.etincelles(p,h.avant(V()).negate().setY(.9),g?30:18,lame?J.ton[1]:'#ffd27a',1.4);J.choc(g?.10:.055,g?.020:.010);J.compter();if(x.geant.degats&&!x.fini)blesse(h,J,x.geant.degats/Math.max(1,x.nc??=compte(h,x.geant)),z)}
const compte=(h,sc)=>sc.T.reduce((n,s)=>n+(s.s?suite(h.nom,s.s).ev.filter(e=>['coup','gros','tir'].includes(e[1])).length:s.ouvre||s.fendre||s.passe?1:0),0);
const blesse=(h,J,d,z)=>{const e=h.ex.e;if(!e.vivant)return;const v=e.scene;e.scene=null;e.blesser(d*h.r.degats,z=='tete'||!h.ex.geant.vif?'tete':z,[0,.4,0],.3,V(),J);if(e.vivant)e.scene=v};
const decapiter=(h,J)=>{const e=h.ex.e,p=e.os('head');J.fx.debris(p,V(0,4,0).addScaledVector(h.avant(V()),6),46,.05,.20,3,6);J.fx.eclat(p,3.2,J.ton,.2);J.fx.onde(p,4,.4);J.part.etincelles(p,V(0,1,0),50,J.ton[1],1.8);if(J.mcx){const o=J.mcx.detacher(e,'head',{ton:J.ton[1],v:h.avant(V()).multiplyScalar(3).add(V(0,5,0))});if(o){o.w.multiplyScalar(.25);o.lourd=1}}else{const b=e.corps.B.head;b.scale.setScalar(.001);e.sansTete=true}son('brise');son('gros');J.choc(.14,.035);J.enc=.12;h.pv=Math.min(100,h.pv+10)};
/** Une image de la scène. */
export function majScene(h,dt,J){const x=h.ex,e=x.e,sc=x.geant;let s=x.s;x.t+=dt;
 // la caméra reste un instant sur ce qui s'effondre ; la moindre commande rend la main
 if(x.apres){x.apres-=dt;const r=GESTE.garde(h,1,dt,s);h.afficher(r[0],dt);h.tr.maj(null,false,dt);if(x.apres<=0){x.apres=0;finir(h,J)}return}
 x.gt+=dt;x.u+=dt/x.d;const u=Math.min(1,x.u);
 // le géant
 if(!sc.vif&&e.vivant){x.gk=Math.min(1,x.gk+dt/(x.gd||.22));const G=GP[x.gn||'genou'](x.gt);e.fk=1;e.afficher(x.gk<1&&x.g0?mix(x.g0,G,lisse(x.gk)):G,dt);if((x.gn=='ventre'||x.gn=='dos')&&x.gk>=1&&!x.boum){x.boum=1;const p=e.pos.clone();J.fx.poussiere(p,16,1,5);J.creuser(p.clone(),2.4);J.fx.onde(p,8,.6);J.part.fissure(p,5);J.secouer(.035);son('geant',{v:.8})}}
 // le combattant : trajet vers l'ancre, qui bouge avec le géant
 const but=coin(e,s.a||SOL(0,1)),k=s.s?Math.min(1,x.u*x.d/.09):s.passe||s.fendre?u:s.p=='pend'?u*u*(1.6-.6*u):s.p=='course'?u:lisse(u);h.pos.lerpVectors(x.de,but,k);if(s.arc)h.pos.y+=Math.sin(PI*u)*s.arc*e.ech*.55;if(s.a?.[0]=='sol'&&k>=1)h.pos.y=J.monde.sol(h.pos.x,h.pos.z,h.pos.y+.5);
 const cap=e.cap+(s.cap||0)*D;h.cap+=angle(h.cap,cap)*(1-Math.exp(-(s.passe?60:22)*dt));let p,bx=0,ry=0,tr=false;
 if(s.s){const t0=x.vu,t=x.vu=x.u*x.d*s.vit,q=lire(x.c,Math.min(t,x.c.dur-.01)),l=locale(q);p=l.p;tr=!!q.tr;
  if(s.bas)p=penche(h,p);for(const v of x.c.ev)if(t0<v[0]&&t>=v[0]){if(v[1]=='coup'||v[1]=='gros'||v[1]=='tir')impact(h,J,v[1],v[2],v[3],v[4],v[5]);else if(typeof v[1]=='string'&&v.length==2)son(v[1])}if(!x.sif){x.sif=1;son('lame')}
 }else{[p,bx,ry]=GESTE[s.p](h,u,dt,s);tr=!!(s.passe||s.fendre||s.ouvre)}
 // une lame ouvre la pierre pendant toute la descente
 if(s.ouvre){const l=h.lame();if(l){J.part.etincelles(l[1],V(0,1,0).addScaledVector(e.avant(V()),-1),3,'#ffd27a',1.3);J.fx.debris(l[1],V(0,1,0).addScaledVector(e.avant(V()),-3),2,.04,.14,2,2)}if((x.ouv-=dt)<0){x.ouv=.12;e.corps.choc('torse',[0,-.6,0],.4);J.fx.trait(l?l[1]:h.pos,3);J.choc(.012,.008);son('coup',{v:.7});if(sc.degats)blesse(h,J,sc.degats/compte(h,sc)/5,'tete')}}
 if((s.passe||s.fendre)&&!x.pas&&u>.45){x.pas=1;const c=s.fendre?e.os('spine01'):e.os(['spine05','upperarm01_L','neck01','lowerleg01_L','spine03','spine01'][x.i/2%6|0]);J.fx.trait(c,e.haut*1.5);J.fx.eclat(c,2,J.ton);J.fx.debris(c,V(0,2,0),20,.04,.16,2.4,3);J.part.etincelles(c,V(0,1,0),24,J.ton[1],1.5);e.corps.choc('torse',[al(-1,1),.5,0],.6);J.choc(.05,.014);J.compter();if(s.fendre)J.enc=.10;if(sc.degats)blesse(h,J,sc.degats/compte(h,sc),'tete');son('coup');son('tranche',{v:.5})}
 if(s.fouille&&(x.fo=(x.fo||0)-dt)<=0){x.fo=.10;const p=e.coeur?.position||e.os('spine01');J.fx.debris(p,h.avant(V()).multiplyScalar(-3).setY(1.5),5,.02,.07,1.4,1.4);J.part.etincelles(p,h.avant(V()).negate().setY(.7),6,'#ff6a2a',1.2);e.effeuiller?.(J,1,p,h.avant(V()).negate());son('coup',{v:.5,h:.8});J.choc(.02,.010)}
 if(s.coeur&&!x.co&&u>.35){x.co=1;h.corps.B.armeL?.scale.setScalar(.001);e.pris=h;const p=e.os('spine01');J.enc=.12;J.choc(.16,.035);J.ralentir?.(.35,.3);J.fx.eclat(p,3,['#ffffff','#ff5a1a'],.2);J.part.etincelles(p,h.avant(V()).negate().setY(.8),60,'#ff6a2a',1.9);J.fx.debris(p,h.avant(V()).multiplyScalar(-4).setY(3),30,.03,.12,2.4,3);son('tranche');son('gros');son('geant');parler('rage',{p:3})}
 if(x.co&&!s.broie&&e.effeuiller&&(x.ef=(x.ef||0)-dt)<=0){x.ef=.09;e.effeuiller(J,1,null,V())}
 if(s.broie&&!x.br){x.br=1;const p=h.os('wrist_L');J.fx.eclat(p,2.2,['#ffffff','#ff5a1a'],.2);J.part.etincelles(p,V(0,1,0),70,'#ff6a2a',1.8);J.fx.onde(h.pos,9,.6);J.enc=.12;J.choc(.12,.03);son('brise');son('gros');e.broye=true;h.corps.B.armeL?.scale.setScalar(1)}
 if(s.grenade&&!x.gre){x.gre=1;son('recharge');parler('rage',{p:3})}
 h.piv.rotation.set(bx,0,0);h.piv.rotation.y=ry;h.piv.position.y=h.hh;h.corps.vent=5;h.afficher(p,dt);h.tr.maj(h.lame(),tr,dt);
 if(!e.vivant&&!x.fini){return finir(h,J)}
 if(x.u>=1){x.pas=0;x.sif=0;if(s.fin=='tete')decapiter(h,J);if(!suivant(h,J))terminer(h,J)}}
/** Buste tourné vers ce qui se trouve sous ses pieds, jambes fléchies. */
export function penche(h,p){const b=plongeon(h.nom,true),pied=p.pr[1]>.35,r={...p,c:[p.c[0]*.5,b.c[1]*.62,p.c[2]*.4],pl:b.pl,pr:pied?p.pr:b.pr,b:[p.b[0]+8,p.b[1],p.b[2]],t:[p.t[0]+10,p.t[1],p.t[2]]};for(const k of['ml','mr'])r[k]=[p[k][0],p[k][1]-.16,p[k][2]*.94];return r}
function terminer(h,J){const x=h.ex,e=x.e,sc=x.geant;x.fini=true;if(sc.brise){const c=e.centre(),[a,b,d]=sc.brise,E=V(0,b*2.5,0);J.enc=.16;J.choc(.16,.04);J.recul=1;h.pv=Math.min(100,h.pv+40);h.fureur=Math.min(100,h.fureur+30);J.gain?.(40);J.effroyer(50,e);parler('rage',{p:3});if(sc.boum){J.fx.eclat(e.os('head'),4,['#ffffff','#ff9a3a'],.25);J.part.fumee(e.os('spine01'),12,1.2);J.fx.onde(e.pos,12,.7);son('impact');son('geant')}
   let plan=null;if(sc.plan){const[l,u,f]=sc.plan,g=V(Math.cos(e.cap),0,-Math.sin(e.cap)).multiplyScalar(l).add(V(0,u,0)).addScaledVector(e.avant(V()),f).normalize();plan=[e.os('spine03'),g];plan.grand=e.ech}e.scene=null;e.mourir(J,E,plan)}
 if(sc.brise){x.apres=.85;return}finir(h,J)}
function finir(h,J){const x=h.ex,e=x.e,sc=x.geant;h.piv.rotation.set(0,0,0);h.bascule=h.penche=0;h.etat='libre';h.inv=.5;h.combo=-1;h.vloc=0;h.dv=null;h.passer('loco'+J.n++,.25);J.execFin();
 if(e.vivant){e.scene=null;if(!sc.vif&&e.etat=='exec'){e.etat='sonne';e.sonne=sc.fini=='nuque'?.3:1.8;e.passer('attente',.4)}
  // le contre se termine debout sur ses épaules : la nuque est à lui
  if(sc.fini=='nuque'){h.juche={k:e,t:1,T:.2,p0:h.pos.clone(),a:0,r:0,taille:0,ts:9,n:-1};e.monte=h;e.tmonte=0;h.air=true;h.sauts=1;h.passer('juche'+J.n++,.2);return}}
 h.air=h.pos.y>J.monde.sol(h.pos.x,h.pos.z,h.pos.y+.3)+.2;h.sauts=h.air?1:0;h.vy=0;return null}
// ---------------------------------------------------------------- caméra des scènes : angle, distance et hauteur suivent des repères, en tailles de géant
export function camScene(h,J,cam){const x=h.ex,e=x.e,L=x.geant.cam;if(!L)return null;let i=0;while(i<L.length-1&&L[i+1][0]<=x.t)i++;const A=L[i],B=L[Math.min(i+1,L.length-1)],u=B===A?0:lisse((x.t-A[0])/(B[0]-A[0])),m=A.map((a,k)=>a+((k==1?((B[1]-a+540)%360-180):B[k]-a))*u),H=e.geantVrai||e.haut,a=e.cap+m[1]*D,c=V(e.pos.x+Math.sin(a)*m[2]*H,e.pos.y+m[3]*H+.4,e.pos.z+Math.cos(a)*m[2]*H),r=V(h.pos.x,h.pos.y+1,h.pos.z).lerp(e.os('spine01'),m[4]*.6);const k=J.monde.camera?.(r,c)??1;if(k<1)c.lerpVectors(r,c,Math.max(.25,k));c.y=Math.max(c.y,.35);return{c,r}}
