// Les partitions des scènes de duel : poses communes, verrou, échange et mêlées. La mise en scène est dans scenes.js.
import{geste}from'./gestes.js';import{GARDES}from'./mouvements.js';import{compiler,lire}from'./corps.js';import{TECHNIQUES}from'./arts.js';import{composer}from'./choregraphe.js';
// ================================================================ les poses, écrites pour une lame à droite ; Brother les joue en miroir
const STYLE={brother:{s:-1,b:{main:'L',po:[.9,-.4,-.2],g:[.16,-.40,.40],gd:[-.38,0,.93],gL:[0,1,0],gp:[.9,-.4,-.4]},inc:14,bas:.06,lib:{g:[.34,-.50,-.10],gd:[-.1,-.6,.7]}},
 kitsune:{s:1,b:{po:[.9,-.4,-.3]},inc:0,bas:0,lib:{g:[.52,-.34,-.24],gL:[.6,.4,.5]}},
 cuman:{s:1,b:{po:[.8,-.4,-.4],g:[.46,-.46,-.10],gd:[.2,-.7,.6],gL:[.2,.7,.6],gp:[.9,-.1,-.5]},inc:-4,bas:.02,lib:{g:[.56,-.20,-.20],gd:[.5,-.4,.5],gL:[.2,.8,.4],gp:[.9,-.1,-.5]}}};
export const FA={G:[.13,.42,6],D:[-.15,-.42,30,0,34]},FB={G:[.15,-.42,-26,0,34],D:[-.13,.42,-4]},LARGE={G:[.22,.40,12],D:[-.22,-.46,40,0,22]};
/** o : pose ; Q : appuis. Le style ajoute sa voussure et sa main libre. */
export const F=(n,o,Q={})=>{const S=STYLE[n],q={...o};q.y=(o.y||0)*S.s;if(o.hy)q.hy=o.hy*S.s;if(o.cote)q.cote=o.cote*S.s;if(o.cx)q.cx=o.cx*S.s;q.inc=(o.inc??6)+(o.dos?0:S.inc);q.bas=(o.bas??.12)+(o.haut?0:S.bas);delete q.dos;delete q.haut;if(o.lib){delete q.lib;Object.assign(q,S.lib)}
 let{G,D}=Q;if(S.s<0&&G){const m=f=>[-f[0],f[1],-f[2],...f.slice(3)];[G,D]=[m(D),m(G)]}return{...q,...(G?{G,D}:{})}};
const COURSE={y:-46,inc:34,bas:.20,m:[.46,-.34,-.40],L:[.60,-.20,-.77]},
 C1={y:4,inc:18,bas:.14,cz:.08,m:[-.08,.04,.80],L:[-.44,.62,.64]},W1={y:-54,inc:8,bas:.10,m:[.44,.44,-.12],L:[.30,.70,-.64]},
 W2={y:46,inc:12,bas:.14,m:[-.44,.18,.36],L:[-.70,.46,-.54]},C2={y:0,inc:16,bas:.14,cz:.08,m:[.02,.02,.82],L:[.46,.55,.70]},
 W3={y:-10,inc:-14,bas:.02,hp:-6,m:[-.06,.84,-.04],L:[0,.30,-.95],po:[1,.3,-.1]},C3={y:0,inc:28,bas:.24,cz:.12,m:[-.12,.06,.82],L:[-.05,.56,.83]},
 W4={y:-58,inc:24,bas:.32,m:[.50,-.48,-.32],L:[.55,-.45,-.70]},C4={y:6,inc:16,bas:.26,cz:.08,m:[-.04,-.26,.84],L:[-.34,.34,.88]},
 GARDE_={y:-30,inc:8,bas:.14,m:[.22,-.30,.50],L:[-.10,.52,.85]};
export const LIBRE={brother:{lib:1},kitsune:{},cuman:{lib:1}};
export const clip=(n,k,ev=[],tr=[])=>{const c=geste(9,k,{base:{...STYLE[n].b,...F(n,GARDE_,FA),w:[0,0,0]},ev:ev.map(t=>[t]),tr});c.ev=[];c.lame=n=='brother'?'L':'R';compiler(c,GARDES);return c};
/** Le verrou : lames croisées, front contre front. dom : c'est lui qui écrase l'autre. */
const verrou=(n,dom)=>{const f=o=>({...F(n,{...o,...LIBRE[n]},o.Q)}),main=n=='brother'?{g:[-.02,.16,.60],gd:[-.7,.3,.6],gL:[0,.4,.9]}:{},P=dom?{inc:30,bas:.10,cz:.16,m:[-.10,.12,.56],L:[-.52,.74,.42]}:{inc:-4,bas:.30,cz:-.02,hp:-8,m:[-.10,.22,.50],L:[-.52,.74,.42]},pr=(d,x={})=>({...F(n,{...P,y:4+d*4,inc:P.inc+d*3,bas:P.bas+(dom?-.01:.02)*d,m:[P.m[0]+.02*d,P.m[1]+(dom?.02:-.03)*d,P.m[2]],...x},LARGE),...main});
 return clip(n,[[0,f({...COURSE,Q:FA})],[.16,f({...COURSE,y:-54,Q:FB})],[.32,f({...W1,Q:FA})],[.42,{...F(n,C1,LARGE)}],[.52,pr(0)],[.78,pr(1)],[.98,pr(-.4)],[1.22,pr(1.6)],[1.42,pr(.6)],[1.52,pr(2.4)],
  [1.62,f({y:-34,inc:dom?4:-16,bas:.06,haut:1,cz:-.10,hp:-6,m:[.44,.34,.30],L:[.36,.86,-.10],Q:{G:[.16,.40,8,.10,-10],D:[-.16,-.20,20,.04,20]}})],[1.80,f({y:-44,inc:20,bas:.20,m:[.60,-.14,-.10],L:[.80,.10,-.40],Q:LARGE})],[2.02,{...F(n,{y:-46,inc:46,bas:.44,cz:.02,hp:-8,m:[.62,-.36,-.26],L:[.76,-.10,-.60],g:[.10,-.92,.46],gd:[0,-.7,.6],gL:[0,.5,.8]},{G:[.24,.56,14],D:[-.22,-.56,50,0,26]})}],[2.30,{...F(n,{y:-44,inc:42,bas:.42,hp:-10,m:[.60,-.34,-.26],L:[.76,-.10,-.60],g:[.10,-.90,.46],gd:[0,-.7,.6],gL:[0,.5,.8]},{G:[.24,.56,14],D:[-.22,-.56,50,0,26]})}],[2.75,f({...GARDE_,Q:FA})]],[.42],[[.32,.46],[1.54,1.74]])};
/** L'échange : quatre fers croisés, une signature, puis les deux se traversent. q : 'A' le joueur, 'B' le rival ; sig : le rival qui signe. */
const echange=(n,q,sig)=>{const f=(o,Q)=>F(n,{...o,...LIBRE[n]},Q),K=[[0,f(COURSE,FA)],[.18,f(W1,FB)],[.30,f(C1,FA)],[.43,f(W2,FA)],[.55,f(C2,FB)],[.68,f(W3,FB)],[.80,f(C3,LARGE)],[.93,f(W4,LARGE)],[1.05,f(C4,FA)]];
 if(q=='B'){if(sig=='brother'){const T_=(o,q)=>F(n,{y:-34,bas:.18,m:[.30,-.40,.10],L:[.1,.5,-.8],gp:[.9,-.7,-.1],arme:'pompe',...o,...q},LARGE),VI={inc:10,g:[.02,-.10,.44],gd:[-.58,.06,.80],gL:[0,1,0]},RE={inc:-6,g:[.05,-.02,.28],gd:[-.56,.24,.79],gL:[-.05,.98,-.2]};K.push([1.17,T_({inc:2,g:[.18,.30,-.10],gd:[.1,.6,-.7],gL:[.2,.8,.5]})],[1.33,T_(VI)],[1.37,T_(VI)],[1.41,T_(RE)],[1.50,T_({...RE,g:[.07,-.08,.32]})],[1.58,T_(VI)],[1.63,T_(RE)],[1.80,T_({...RE,arme:null})])}
  else if(sig=='kitsune')K.push([1.18,f({y:-50,inc:40,bas:.30,m:[.44,-.34,-.30],L:[.70,-.10,-.70]},FB)],[1.38,f({y:-54,inc:44,bas:.32,cote:-14,m:[.46,-.30,-.34],L:[.74,-.06,-.66]},FA)],[1.50,f(W1,FB)],[1.62,f(C1,FA)],[1.78,f({...C1,inc:22},FA)]);
  else K.push([1.22,f({y:-20,inc:-14,bas:.08,haut:1,m:[.60,.10,-.16],L:[.70,.50,-.50]},{G:[.10,.40,8,.70,-6],D:[-.12,-.10,30]})],[1.36,f({y:-22,inc:-40,bas:.05,haut:1,cz:-.16,hp:16,m:[.64,.16,-.20],L:[.66,.56,-.50]},{G:[.06,1.0,6,.78,-54],D:[-.12,-.06,34]})],[1.46,f({y:-22,inc:-36,bas:.05,haut:1,cz:-.14,hp:14,m:[.64,.14,-.20],L:[.66,.56,-.50]},{G:[.06,.98,6,.76,-54],D:[-.12,-.06,34]})],[1.66,f({y:-10,inc:-6,bas:.04,haut:1,m:[.50,-.10,.30],L:[.50,.80,.10]},LARGE)])}
 else{if(sig=='brother')K.push([1.24,f({y:-16,inc:4,bas:.18,m:[.24,-.40,.40],L:[-.1,.5,.85]},LARGE)],[1.36,f({y:-34,inc:2,cote:30,cx:-.20,bas:.24,tete:12,m:[.40,-.44,.20],L:[.3,.4,.85]},LARGE)],[1.46,f({y:-30,inc:2,cote:26,cx:-.18,bas:.24,tete:10,m:[.40,-.44,.20],L:[.3,.4,.85]},LARGE)],[1.58,f({y:22,inc:4,cote:-30,cx:.20,bas:.26,tete:-12,m:[.20,-.44,.40],L:[-.2,.5,.85]},LARGE)],[1.70,f({y:16,inc:6,cote:-20,cx:.14,bas:.24,m:[.20,-.40,.44],L:[-.2,.5,.85]},LARGE)]);
  else if(sig=='kitsune')K.push([1.24,f({...GARDE_,inc:10},FA)],[1.40,f({y:-10,inc:12,hy:-20,bas:.16,m:[.26,-.10,.40],L:[-.1,.8,.6]},FA)],[1.54,f({y:-30,inc:10,hy:-46,bas:.20,m:[.20,.62,-.10],L:[.10,-.90,-.42],po:[1,.3,-.2]},LARGE)],[1.62,f({y:-34,inc:16,hy:-46,bas:.26,m:[.18,.56,-.16],L:[.14,-.90,-.42],po:[1,.3,-.2]},LARGE)],[1.78,f({y:-34,inc:12,hy:-46,bas:.24,m:[.18,.58,-.14],L:[.14,-.90,-.42],po:[1,.3,-.2]},LARGE)]);
  else K.push([1.24,f({y:0,inc:10,bas:.16,m:[-.04,-.06,.50],L:[-.55,.82,.12]},LARGE)],[1.36,F(n,{y:0,inc:16,bas:.18,m:[-.16,-.04,.40],L:[-.60,.78,.10],g:[-.10,-.04,.42],gd:[-.7,.5,.4]},LARGE)],[1.46,F(n,{y:0,inc:40,bas:.24,cz:-.10,m:[-.14,-.10,.40],L:[-.60,.78,.10],g:[-.08,-.10,.42],gd:[-.7,.5,.4]},LARGE)],[1.70,F(n,{y:0,inc:42,bas:.34,m:[-.10,-.12,.44],L:[-.55,.80,.20],g:[-.04,-.12,.44],gd:[-.7,.5,.4]},LARGE)])}
 // l'attente, puis la coupe au passage : la lame part de la hanche opposée
 const IAI={y:52,inc:26,bas:.32,m:[-.42,-.44,.16],L:[-.50,-.16,-.85],po:[1,-.2,.1]},OUV={y:-44,inc:26,bas:.34,cz:.10,m:[.84,.10,.26],L:[.84,.16,.52],po:[.8,-.5,-.3]};
 K.push([2.02,f({...IAI,inc:20},FA)],[2.52,f({...IAI,inc:30,bas:.36},FA)],[2.60,f({...IAI,inc:36},FB)],[2.68,f({y:0,inc:30,bas:.30,m:[.14,-.04,.86],L:[-.10,.10,.99]},FA)],[2.74,f(OUV,{G:[.12,.60,6],D:[-.16,-.56,40,0,40]})],[3.40,f({...OUV,inc:28,bas:.36},{G:[.12,.60,6],D:[-.16,-.56,40,0,40]})],[3.66,f({y:-20,inc:6,bas:.10,m:[.50,-.56,.16],L:[.70,-.60,.36]},FA)],[4.0,f(GARDE_,FA)]);
 return clip(n,K,[.30,.55,.80,1.05,2.68],[[.20,.34],[.45,.58],[.70,.84],[.95,1.10],...(q=='B'&&sig=='kitsune'?[[1.52,1.66]]:[]),[2.60,2.78]])};
/** Déjà à genoux après la mise à mort : la chute reprend de là. */
export const GENOU={brother:['refus',.44],kitsune:['reverence',2.0],cuman:['rire',.58]};
const cache={},pieces_=(nom,n,...a)=>cache[nom+n+a]??=(nom=='verrou'?verrou:echange)(n,...a);
export const pieces=pieces_;
export const PIECES=Object.fromEntries(['brother','kitsune','cuman'].map(n=>[n,{get v_dom(){return verrou(n,true)},get v_sub(){return verrou(n,false)},get eB(){return echange(n,'B',n)},get eAb(){return echange(n,'A','brother')},get eAk(){return echange(n,'A','kitsune')},get eAc(){return echange(n,'A','cuman')}}]));
// ================================================================ les mêlées
// Trois ou quatre phrases qui se répondent : l'un enchaîne, l'autre pare et reprend la main, jusqu'au coup qui projette.
const P_={brother:{ouvre:[['epaule','crosse','crosse_rev'],['revers','retour','genou'],['front','coude','montant'],['stg','crosse_pompe'],['pic','crosse','genou','coude']],
  repond:[['p_crosse','genou','coude','crosse_pompe'],['p_dessous','rafale','montant'],['p_saisie','front','front','genou'],['p_dessous','coude','stg'],['p_haut','coude','tir_ventre','crosse'],['p_crosse','pompe','crosse_pompe']],
  final:[['p_crosse','genou','pompe_vol'],['p_dessous','crosse_pompe','pompe_vol'],['p_saisie','front','front','botte_k'],['p_haut','coude','montant','pompe_vol']]},
 kitsune:{ouvre:[['kiriage','kesa','yoko_d'],['yoko','yoko_d','kesa'],['tsuki','kiriage_d','kesa_d'],['kesa','kesa_d','tour']],
  repond:[['p_age','kesa','yoko_d','pommeau'],['p_glisse','kiriage','kesa_d'],['p_gauche','yoko','tir_grace'],['p_bas','pommeau','kesa','kiriage_d'],['p_age','tour','yoko']],
  final:[['p_age','tour','pied'],['p_glisse','kesa','kesa_d','pied'],['p_bas','kiriage','iai'],['p_gauche','yoko','kesa','pied']]},
 cuman:{ouvre:[['gifle','gifle_r','sabre_d'],['poing','crochet','tete'],['sabre_d','sabre_g','botte'],['tete','genou','crochet']],
  repond:[['p_balaie','crochet','remonte'],['p_sabre','tete','genou','poing'],['p_pied','sabre_d','sabre_g'],['p_recule','gifle','gifle_r','crochet'],['p_balaie','taille','garde_poing']],
  final:[['p_balaie','genou','retourne'],['p_sabre','tete','retourne'],['p_pied','crochet','botte'],['p_balaie','poing','crochet','retourne']]}};
const vus={},tirer=(n,g)=>{const k=n+g,L=P_[n][g];let s=vus[k];if(!s?.length)s=vus[k]=L.map((_,i)=>i).sort(()=>Math.random()-.5);return L[s.pop()]};
/** Une phrase où elle change de place : à chaque coup, l'angle d'où elle frappe, en degrés autour de l'ennemi. */
const O=(S,orb)=>Object.assign(S,{orb});
{const k=P_.kitsune;k.ouvre=[O(['tire','ciseaux','kesa_d'],[0,150,-70]),O(['kiriage','volte','tire'],[0,-140,70]),O(['yoko','tire','eventail'],[0,170,340]),['tsuki','tire','volte'],O(['kesa','kesa_d','tire','ciseaux'],[0,120,240,360])];
 k.repond=[['p_age','tire','volte'],O(['p_glisse','kesa','tire','eventail'],[0,0,150,-60]),['p_gauche','tire','dessous','dechire'],['p_bas','empale','vrille','ciseaux'],O(['p_age','kiriage','volte','kesa_d'],[0,0,-160,60]),O(['p_gauche','tire','yoko','ciseaux'],[0,0,180,330])];
 k.final=[['p_age','empale','vrille','arrache'],O(['p_glisse','kesa','empale','arrache'],[0,0,165,165]),['p_gauche','tire','dessous','dechire'],O(['p_bas','tire','volte','ciseaux','pied'],[0,0,150,-90,0]),O(['p_age','eventail','volte','iai'],[0,0,180,360]),O(['p_age','tire','kesa_d','dessous','dechire'],[0,0,130,-110,-110])]}
const COLLE=new Set(['empale','vrille','dessous','dechire','arrache']);
/** Le Cuman et sa grenade. */
export const BOMBES=[['p_balaie','tete','bombe_pose','botte'],['p_sabre','genou','bombe_jet','bombe_tir'],['p_pied','crochet','bombe_pose','retourne'],['p_recule','gifle','bombe_jet','bombe_tir']];
export const PHRASES=P_;
/** Les coups et les gardes de chacun, pour celui qui reçoit la phrase. */
const COUP_=[[W1,C1],[W2,C2],[W3,C3],[W4,C4]],BLOC_=[{y:-8,inc:-4,bas:.18,cz:-.06,hp:-4,m:[-.10,.40,.44],L:[-.82,.54,.16]},{y:22,inc:2,bas:.17,cz:-.04,m:[-.20,.08,.48],L:[-.28,.94,.20]},{y:-34,inc:2,bas:.17,cz:-.04,m:[.34,.06,.42],L:[.14,.96,.18]}];
const memo={},fait=(k,f)=>memo[k]??=f();
export const coup=(n,i)=>fait('c'+n+i,()=>{const[w,c]=COUP_[i%4];return clip(n,[[0,{...F(n,{...GARDE_,...LIBRE[n]},FA)}],[.13,F(n,{...w,...LIBRE[n]},FB)],[.24,F(n,{...c,...LIBRE[n]},FA)],[.6,F(n,{...c,...LIBRE[n]},FA)]],[],[[.15,.26]])}),
 bloc=(n,i)=>fait('b'+n+i,()=>clip(n,[[0,F(n,BLOC_[i%3],LARGE)],[1,F(n,BLOC_[i%3],LARGE)]])),
 course=n=>fait('r'+n,()=>clip(n,[[0,F(n,{...COURSE,...LIBRE[n]},FA)],[.17,F(n,{...COURSE,y:-54,...LIBRE[n]},FB)],[.34,F(n,{...COURSE,...LIBRE[n]},FA)],[.8,F(n,{...COURSE,...LIBRE[n]},FA)]])),
 /** Projeté : le dos qui casse, le choc, la main qui racle, et il se redresse. */
 vole=n=>fait('v'+n,()=>clip(n,[[0,F(n,{y:-6,inc:-34,bas:.0,haut:1,dos:1,cz:-.16,hp:26,m:[.60,.24,.44],L:[.40,.70,.60],g:[.60,.10,.50]},{G:[.14,.46,8,.26,-34],D:[-.16,.34,20,.16,-24]})],[.16,F(n,{y:-10,inc:-62,bas:-.04,haut:1,dos:1,cz:-.20,hp:30,m:[.66,.30,.30],L:[.50,.70,.40],g:[.66,.20,.40]},{G:[.14,.66,8,.46,-40],D:[-.16,.50,20,.34,-30]})],[.34,F(n,{y:-30,inc:12,bas:.44,cz:-.04,hp:4,m:[.62,-.30,-.10],L:[.76,-.06,-.60],g:[.20,-.80,.40]},{G:[.24,.50,14],D:[-.22,-.56,50,0,26]})],[.48,F(n,{y:-46,inc:46,bas:.46,cz:.02,hp:-8,m:[.62,-.36,-.26],L:[.76,-.10,-.60],g:[.10,-.92,.46],gd:[0,-.7,.6],gL:[0,.5,.8]},{G:[.24,.56,14],D:[-.22,-.56,50,0,26]})],[.92,F(n,{y:-44,inc:40,bas:.42,hp:-12,m:[.60,-.34,-.26],L:[.76,-.10,-.60],g:[.10,-.90,.46],gd:[0,-.7,.6],gL:[0,.5,.8]},{G:[.24,.56,14],D:[-.22,-.56,50,0,26]})],[1.22,F(n,GARDE_,FA)],[1.6,F(n,GARDE_,FA)]])),
 fige=n=>fait('g'+n,()=>clip(n,[[0,F(n,GARDE_,FA)],[2,F(n,GARDE_,FA)]]));
/** Le corps qui encaisse suit la partition de la statue, mais ses poignets sont les siens : l'arme reste dans l'axe de l'avant-bras. */
export const poignets=(n,q)=>{const g=lire(fige(n),0);return{...q,el:g.el,er:g.er,sain:1}};
// ================================================================ l'éclair : Red Kitsune, deux lames, et l'ennemi au milieu
const DEUXL={g:[.40,-.30,.30],gd:[.3,-.2,.9],gL:[.2,.95,.1],gp:[.9,-.3,-.3]};
export const eclair=()=>fait('ecl',()=>{const f=(o,Q)=>F('kitsune',{...DEUXL,...o},Q),FX={G:[.12,.60,6],D:[-.16,-.56,40,0,40]},GX={G:[.16,-.56,-30,0,40],D:[-.12,.60,-4]},
 A={y:-46,inc:34,bas:.36,m:[.82,.06,.24],L:[.90,.16,.40],po:[.9,-.4,-.3],g:[.20,-.10,.56],gd:[-.8,0,.6],gL:[.2,.96,.2]},B={y:46,inc:36,bas:.36,m:[-.36,-.20,.56],L:[-.84,.10,-.50],po:[.9,-.3,.1],g:[.78,.0,.24],gd:[.3,.1,-.95],gL:[-.50,-.30,.80]},K=[[0,{...f({...GARDE_,g:[.18,-.62,.10],gd:[-.2,-.2,.95],gL:[.1,.75,.65]},FA),arme:null}],[.16,{...f({y:34,inc:18,bas:.24,m:[-.10,-.30,.56],L:[-.60,.50,.62],g:[.14,-.66,.04],gd:[-.2,-.2,.95],gL:[.1,.75,.65]},FA),arme:'waki_r'}],[.34,{...f({y:-10,inc:-4,bas:.06,m:[-.10,.20,.60],L:[-.62,.74,.20],g:[-.10,.10,.62],gd:[-.7,.2,.7],gL:[.55,.80,.0]},FA),arme:'waki_r'}],[.52,f({y:40,inc:40,bas:.46,cz:-.06,m:[-.40,-.40,.30],L:[-.70,-.10,-.70],g:[.62,-.20,-.10],gd:[.3,.1,-.95],gL:[-.4,.6,.7]},FB)]];
 for(let i=0;i<8;i++)K.push([.60+i*.16,f(i%2?B:A,i%2?GX:FX)],[.68+i*.16,f(i%2?{...B,y:20}:{...A,y:-60},i%2?GX:FX)]);
 // dos à l'ennemi : elle glisse, se redresse, et la petite lame rentre au fourreau
 K.push([1.94,f({y:-50,inc:30,bas:.48,m:[.84,-.10,.10],L:[.90,-.06,-.40],g:[.80,-.10,.0],gd:[.3,.1,-.95],gL:[-.5,.5,.7]},FX)],[2.30,f({y:-44,inc:26,bas:.46,m:[.82,-.14,.08],L:[.90,-.10,-.40],g:[.78,-.14,.0],gd:[.3,.1,-.95],gL:[-.5,.5,.7]},FX)],[2.72,{...f({y:-6,inc:4,bas:.12,hp:6,m:[.56,-.62,.10],L:[.66,-.70,.20],g:[.24,-.30,.42],gd:[-.4,-.2,.9],gL:[.1,.8,.6]},FA),arme:'waki_r'}],[2.98,{...f({y:10,inc:6,bas:.10,hp:10,m:[.56,-.66,.08],L:[.60,-.76,.20],g:[.16,-.60,.10],gd:[-.2,-.2,.95],gL:[.1,.75,.65]},FA),arme:null}],[3.10,f({y:12,inc:10,bas:.10,hp:16,m:[.56,-.68,.08],L:[.60,-.78,.18],g:[.15,-.66,.05],gd:[-.2,-.2,.95],gL:[.1,.75,.65]},FA)],[3.9,f({y:10,inc:6,bas:.08,hp:8,m:[.54,-.68,.10],L:[.60,-.78,.18],g:[.16,-.66,.06],gd:[-.2,-.2,.95],gL:[.1,.75,.65]},FA)]);
 return clip('kitsune',K,[],[[.52,1.96]])});
/** Celui qui est au milieu : il pare une fois, puis il ne voit plus que des traits. */
export const cible=n=>fait('cib'+n,()=>{const f=(o,Q=LARGE)=>F(n,{...o,...LIBRE[n]},Q),P=[{y:-34,inc:20,cote:8,bas:.16,m:[.50,-.10,.30],L:[.4,.8,.3]},{y:36,inc:14,cote:-10,bas:.18,m:[.10,-.40,.50],L:[-.2,.6,.75]},{y:10,inc:-18,dos:1,bas:.08,haut:1,hp:-16,m:[.60,.10,.10],L:[.6,.7,.2]},{y:-20,inc:34,bas:.24,m:[.24,-.54,.40],L:[.1,.3,.95]}];
 const K=[[0,f(GARDE_,FA)],[.34,f(GARDE_,FA)],[.58,F(n,BLOC_[0],LARGE)]];for(let i=0;i<8;i++)K.push([.72+i*.16,i?f(P[(i*3)%4]):F(n,BLOC_[1],LARGE)]);
 K.push([2.05,f({y:0,inc:8,bas:.10,haut:1,m:[.40,-.60,.16],L:[.3,-.2,.93]})],[2.96,f({y:0,inc:6,bas:.09,haut:1,m:[.40,-.62,.14],L:[.3,-.2,.93]})],[3.06,f({y:-14,inc:-20,dos:1,bas:.04,haut:1,hp:-24,m:[.66,.10,.10],L:[.6,.6,.4],g:[.62,.10,.10]})],[3.34,f({y:6,inc:34,hp:14,bas:.58,cz:-.04,m:[.30,-.78,.30],L:[-.1,-.2,.97],g:[.24,-.80,.30]},{G:[.17,.34,10],D:[-.15,-.50,8,.02,74]})],[3.9,f({y:4,inc:30,hp:4,bas:.56,cz:-.02,m:[.28,-.76,.32],L:[-.1,-.2,.97],g:[.24,-.80,.30]},{G:[.17,.34,10],D:[-.15,-.50,8,.02,74]})]);
 return clip(n,K)});
/** Écrit une mêlée. noms : [le joueur, le rival] ; premier : qui ouvre (0 ou 1) ; n : nombre de phrases ; pare : la première est déjà une parade ; suites : phrases imposées. */
export function melee(noms,{premier=1,n=3,pare=false,suites,bombe}={}){const R=[];let t=pare?0:.34,x=premier;for(let i=0;i<n;i++){const der=i==n-1,ct=i>0||pare,g=der?'final':ct?'repond':'ouvre',nom=noms[x],S=suites?.[i]||(bombe&&der&&nom=='cuman'?BOMBES[bombe===true?Math.random()*BOMBES.length|0:bombe-1]:tirer(nom,g)),bl=[],orb=S.orb;S.forEach((_,j)=>{if(j>=(ct?1:0)&&j<S.length-1&&!COLLE.has(_)&&!COLLE.has(S[j+1])&&!/^bombe/.test(_)&&Math.random()<.38)bl.push(j)});
  const c=composer(nom,TECHNIQUES[nom],S,{genre:ct?'contre':'combo',plan:null,sain:1,pare:bl,souffle:orb&&S.map((_,j)=>j&&orb[j]!==orb[j-1]?.07:0)});c.V.sain=1;const h=c.impacts,tp=ct?h[0][0]:0,av=ct?.24-tp:0,d=h.at(-1)[0];
  /* elle file entre deux coups : [départ, arrivée, angle] */const vo=[];if(orb)for(let j=1;j<S.length;j++)if(orb[j]!==orb[j-1]){const a=h.filter(q=>q[5]==j-1).at(-1)?.[0]??0,b=h.find(q=>q[5]==j)?.[0];vo.push([a+.045,b-.05,orb[j-1]*Math.PI/180,orb[j]*Math.PI/180])}
  R.push({x,c,ct,tp,vo,o0:orb?orb[0]*Math.PI/180:0,bl:h.filter(q=>bl.includes(q[5])).map(q=>q[0]),vb:Math.random()*12|0,deb:t,t0:t+av,d,der,S,fin:t+av+d+(der?0:.12)});t=R[i].fin;x=1-x}
 return R}
/** Pour les vérifications : chaque phrase, montée seule, et ce que vit celui qui l'encaisse. */
export const EXTRA=n=>Object.fromEntries((n=='kitsune'?[['x1',['tire','ciseaux','volte']],['x2',['empale','vrille','arrache']],['x3',['dessous','dechire','eventail','couche','cloue']]].map(([k,S])=>[k,composer(n,TECHNIQUES[n],S,{genre:'combo',plan:null,sain:1})]):[]).concat(Object.entries(P_[n]).flatMap(([g,L])=>L.map((S,i)=>[g+i,composer(n,TECHNIQUES[n],S,{genre:g=='ouvre'?'combo':'contre',plan:null,sain:1})]))));
