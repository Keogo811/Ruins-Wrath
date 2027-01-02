// Personnages de cinématique : jamais jouables, jamais en combat. Ils ont des poses, un regard et une marche.
import{Acteur}from'./acteur.js';import{direct}from'./corps.js';import{M}from'./mouvements.js';
const S=Math.sin,C=Math.cos,TAU=2*Math.PI,Z={w:[0,0,0],c:[0,0,0],b:[0,0,0],t:[0,0,0],h:[0,0,0]};
// les bras le long du corps, paumes vers les cuisses
const bas=(e=.10,z=.05)=>({f:[.30,.30],ml:[e,-.95,z],ol:[[0,-1,.12],[0,.12,1]],el:[.4,0,-1],mr:[e,-.95,z],or:[[0,-1,.12],[0,.12,1]],er:[.4,0,-1]});
const SOEUR={
 debout:{...Z,...bas(),t:[2,0,0],h:[4,0,3],pl:[.045,0,.02,9,0],pr:[.045,0,-.02,9,0]},
 montre:{...Z,...bas(),b:[0,8,0],t:[0,10,0],h:[-2,-14,0],mr:[.04,-.06,.93],or:[[0,-.03,1],[0,1,0]],er:[.5,-1,0],doigt:'R',f:[.30,1],pl:[.05,0,.10,6,0],pr:[.05,0,-.08,14,0]},
 tend:{...Z,...bas(),t:[8,4,0],h:[-8,-4,6],mr:[.02,-.26,.86],or:[[0,.05,1],[-1,.1,0]],er:[.5,-1,-.2],f:[.30,.16],pl:[.05,0,.08,6,0],pr:[.05,0,-.08,12,0]},
 echarpe:{...Z,f:[.8,.8],ml:[-.12,-.10,.36],ol:[[-.7,.7,.2],[.2,.2,.9]],el:[.8,-1,.1],mr:[-.10,-.14,.38],or:[[-.7,.7,.2],[.2,.2,.9]],er:[.8,-1,.1],t:[8,0,0],h:[14,0,-3],pl:[.035,0,.02,2,0],pr:[.035,0,-.01,2,0]},
 /** À cheval sur ses épaules : les mains posées sur le casque. */portee:{...Z,f:[.3,.3],c:[0,0,0],t:[10,0,0],h:[6,0,4],ml:[.02,-.30,.44],ol:[[-.2,-.4,.9],[0,.9,.4]],el:[.9,-.4,-.2],mr:[.02,-.30,.44],or:[[-.2,-.4,.9],[0,.9,.4]],er:[.9,-.4,-.2],pl:[.10,.34,.36,4,30],pr:[.10,.34,.36,4,30]},
 penche:{...Z,f:[.35,.35],c:[0,-.05,-.10],b:[14,0,0],t:[26,0,0],h:[-6,0,8],ml:[.02,-.72,.42],ol:[[0,-.6,.8],[0,.8,.6]],el:[.7,0,-.8],mr:[.02,-.72,.42],or:[[0,-.6,.8],[0,.8,.6]],er:[.7,0,-.8],pl:[.045,0,.02,6,0],pr:[.045,0,-.02,6,0]}};
const pas=(f,A,x,lev)=>{f=((f%1)+1)%1;if(f<.6){const u=f/.6;return[x,0,A*(1-2*u),4,u>.6?((u-.6)/.4)**1.6*32:0]}const u=(f-.6)/.4;return[x,lev*S(Math.PI*u),-A+2*A*u*u*(3-2*u),4,32*(1-Math.min(1,u*2))]};
const marche=(P,o)=>t=>{const f=t/o.T,s=S(f*TAU),c=C(f*TAU),p=structuredClone(P);p.pl=pas(f,o.A,o.x,o.l);p.pr=pas(f+.5,o.A,o.x,o.l);p.c=[S((f-.05)*TAU)*o.bal,o.bas+.012*C(2*f*TAU-2.4),0];p.b=[2,-5*c,1.5*s];p.t=[P.t[0]+2,9*c,-2*s];p.h=[P.h[0],P.h[1]-4*c,P.h[2]];if(!o.fixe){p.ml[2]+=.26*-c;p.ml[1]+=.04*Math.abs(c)}if(o.fixe!=2){p.mr[2]+=.26*c;p.mr[1]+=.04*Math.abs(c)}return p};
SOEUR.marche=marche(SOEUR.debout,{T:.92,A:.24,x:.03,l:.07,bal:.012,bas:-.045});
const KITSUNE={
 debout:{...Z,c:[-.02,-.01,0],b:[0,-6,-3],t:[-3,-2,2],h:[2,12,1],pl:[.02,0,.16,6,0],pr:[.05,0,-.10,24,0],ml:[.02,-.70,.40],ol:[[-.35,-.62,.70],[-.2,.75,.62]],el:[.9,-.1,-.5],mr:[.14,-.90,.10],or:[[.02,-.86,.50],[.2,.5,.84]],er:[.5,-.1,-.9]},
 salut:{...Z,c:[0,-.02,-.12],b:[22,0,0],t:[18,0,0],h:[10,0,0],ml:[-.02,-.72,.40],ol:[[-.5,-.5,.7],[-.2,.8,.5]],el:[.9,-.1,-.4],mr:[-.02,-.72,.40],or:[[-.5,-.5,.7],[-.2,.8,.5]],er:[.9,-.1,-.4],pl:[.01,0,.02,4,0],pr:[.01,0,-.02,4,0]},
 regarde:{...Z,c:[-.02,-.01,0],b:[0,14,-3],t:[-4,20,2],h:[-6,44,3],pl:[.02,0,.14,4,0],pr:[.05,0,-.12,28,0],ml:[.10,-.90,.16],ol:[[.02,-.86,.50],[.2,.5,.84]],el:[.6,-.1,-.8],mr:[.16,-.90,-.04],or:[[.02,-.94,.34],[.2,.34,.92]],er:[.5,-.1,-.9]}};
KITSUNE.garde={...KITSUNE.debout,mr:[.24,-.80,.10],or:[[.10,-.72,.62],[.84,-.44,.26]],ml:[.13,-.84,.30],f:[1,1]};
KITSUNE.marche=marche({...KITSUNE.debout,ml:[.06,-.92,.10],ol:[[0,-.95,.3],[.1,.3,.95]]},{T:1.16,A:.33,x:.02,l:.06,bal:.018,bas:-.035});
// recevoir, tenir ce qu'on ne connaît pas, sursauter, faire signe à une ombre, courir sabre bas, frapper
Object.assign(KITSUNE,{prend:{...KITSUNE.debout,t:[4,6,0],h:[10,4,0],mr:[.02,-.34,.74],or:[[-.1,.10,1],[-1,.1,0]],er:[.6,-.9,-.2],f:[1,.2]},
 examine:{...KITSUNE.debout,t:[2,-4,0],h:[16,-14,5],ml:[-.02,-.16,.62],ol:[[0,.05,1],[0,1,-.1]],el:[.8,-.8,-.2],mr:[-.10,-.24,.56],or:[[-.8,.3,.5],[0,.6,.8]],er:[.8,-.8,-.2],f:[.9,.5]},
 recul:{...KITSUNE.debout,b:[-6,0,0],t:[-16,-8,0],h:[-10,10,6],c:[0,-.05,-.10],ml:[.10,.30,.60],ol:[[0,.7,.7],[0,.7,-.7]],el:[.8,-.6,-.2],mr:[.40,-.20,.40],or:[[.4,.6,.7],[0,1,0]],er:[.8,-.6,-.2],pl:[.04,0,.22,4,0],pr:[.06,0,-.26,24,8],f:[.9,.1]},
 frappe:{...KITSUNE.debout,b:[8,-10,0],t:[6,-16,0],h:[-6,20,0],c:[0,-.14,.06],mr:[.04,.62,.42],ml:[.02,.56,.38],or:[[0,.9,.3],[0,-.3,.9]],ol:[[0,.8,.4],[0,-.4,.8]],er:[.9,-.2,.1],el:[.9,-.2,.1],pl:[.05,0,.42,4,0],pr:[.06,0,-.36,20,24],f:[1,1]}});
KITSUNE.porte=(()=>{const g=marche({...KITSUNE.debout,t:[-7,0,0],h:[-3,0,0],ml:[-.02,-.42,.50],ol:[[-.55,.0,.8],[.1,1,0]],el:[.8,-.7,-.4],mr:[-.02,-.42,.50],or:[[-.55,.0,.8],[.1,1,0]],er:[.8,-.7,-.4],f:[.3,.3]},{T:1.16,A:.33,x:.02,l:.06,bal:.018,bas:-.035,fixe:2});return g})();KITSUNE.porteS={...KITSUNE.debout,t:[-7,0,0],h:[-3,0,0],ml:[-.02,-.42,.50],ol:[[-.55,.0,.8],[.1,1,0]],el:[.8,-.7,-.4],mr:[-.02,-.42,.50],or:[[-.55,.0,.8],[.1,1,0]],er:[.8,-.7,-.4],f:[.3,.3]};KITSUNE.danse=t=>{const b=Math.abs(Math.sin(t*Math.PI*1.15));return{...KITSUNE.porteS,c:[-.02,-.01-.035*b,0],h:[-4+11*b,0,5*Math.sin(t*Math.PI*1.15)],t:[-7+2*b,3*Math.sin(t*Math.PI*1.15),0]}};
KITSUNE.pique={...KITSUNE.debout,t:[6,14,0],h:[-2,-8,8],mr:[.0,.06,.90],or:[[0,.05,1],[-1,.1,0]],er:[.6,-.9,-.2],f:[1,.1],doigt:'R'};
KITSUNE.grue={...KITSUNE.debout,c:[.05,-.02,0],b:[0,-6,-8],t:[-4,4,12],h:[6,10,-8],pl:[.06,.46,.34,8,44],pr:[.0,0,-.02,10,0],ml:[.86,.34,.10],ol:[[.6,.75,.1],[0,.2,1]],el:[.5,-.5,-.5],mr:[.90,-.02,.16],or:[[-.75,.1,.6],[0,1,0]],er:[.5,-.5,-.5],f:[.2,1]};
KITSUNE.baisse={...KITSUNE.debout,h:[34,-8,0],t:[6,-4,0]};
KITSUNE.salueO=t=>({...KITSUNE.debout,h:[-4,0,4],mr:[.10+.20*S(t*7),-.02,.62],or:[[0,1,.1],[0,.1,-1]],er:[.6,-1,0],f:[1,.05]});
KITSUNE.course=t=>M.courseK(t*1.05);
const CUMAN={
 debout:{...Z,c:[.03,-.02,0],b:[-3,-8,2],t:[-8,-2,-2],h:[6,12,3],pl:[.15,0,.16,22,0],pr:[.15,0,-.12,34,0],ml:[.16,-.62,.24],ol:[[-.85,-.45,.25],[-.2,.8,.5]],el:[1,.1,-.4],mr:[.22,-.92,.10],or:[[.05,-.92,.4],[.2,.4,.9]],er:[.7,-.1,-.7]},
 defie:{...Z,c:[.03,-.02,.02],b:[-4,-16,2],t:[-10,-10,-3],h:[8,22,6],pl:[.15,0,.24,20,0],pr:[.17,0,-.16,40,0],ml:[.16,-.62,.24],ol:[[-.85,-.45,.25],[-.2,.8,.5]],el:[1,.1,-.4],mr:[.10,-.14,.92],or:[[0,.05,1],[-.9,.4,0]],er:[.7,-.6,-.4]},
 bras:{...Z,c:[0,-.02,0],b:[-3,0,0],t:[-10,0,0],h:[10,0,0],pl:[.17,0,.04,24,0],pr:[.17,0,-.04,24,0],ml:[-.24,-.34,.42],ol:[[-.95,.2,.1],[0,.3,.95]],el:[.9,-.6,.2],mr:[-.24,-.40,.52],or:[[-.95,.1,.1],[0,.2,.98]],er:[.9,-.6,.2]}};
CUMAN.marche=marche({...CUMAN.debout,ml:[.24,-.88,.10],ol:[[.05,-.92,.4],[.2,.4,.9]]},{T:1.24,A:.36,x:.13,l:.08,bal:.035,bas:-.05});
export const POSES={soeur:SOEUR,kitsune:KITSUNE,'kitsune-jadis':KITSUNE,'cuman-jadis':CUMAN};
// les poses où la lame est sortie ; ailleurs elle est au fourreau
const EN_MAIN={'kitsune-jadis':['garde','course','frappe'],'cuman-jadis':['defie']};
/** Un personnage prêt à poser : `const f=await figurant(charger,clone,'soeur');f.jouer('montre');f.maj(dt)`. */
export async function figurant(charger,clone,nom){const c=await charger(nom),a=new Acteur(clone(c.x),c.infos,nom.split('-')[0],1);a.t=0;a.pose='debout';
 /** Le sabre en main, ou au fourreau. */ const O=k=>a.corps.B[k];a.arme=v=>{const x=O('armeR'),y=O('rangee');if(y){x.scale.setScalar(v?1:.0001);y.scale.setScalar(v?.0001:1)}};a.arme(false);
 a.jouer=(q,d=.45)=>{a.pose=q;if(EN_MAIN[nom])a.arme(EN_MAIN[nom].includes(q));a.passer(q,d)};
 const der={x:0,z:0},NAT={marche:.948,porte:.948,course:7.0};a.maj=dt=>{const v=Math.hypot(a.pos.x-der.x,a.pos.z-der.z)/(dt||1);der.x=a.pos.x;der.z=a.pos.z;/* la cadence vient du chemin parcouru : le pied ne glisse pas */a.t+=NAT[a.pose]&&v<14?dt*Math.min(2.4,Math.max(.25,v/(NAT[a.pose]*a.corps.U))):dt;const q=POSES[nom][a.pose];let p=structuredClone(typeof q=='function'?q(a.t):q);const s=S(a.t*TAU/3.4);p.t[0]+=s*1.1;p.h[1]+=S(a.t*TAU/7.3)*2.4;if(p.ml){p.ml=[p.ml[0],p.ml[1]+s*.006,p.ml[2]];p.mr=[p.mr[0],p.mr[1]+s*.006,p.mr[2]]}a.afficher(direct(p),dt)};a.afficher(direct(POSES[nom].debout instanceof Function?POSES[nom].debout(0):structuredClone(POSES[nom].debout)),0);return a}
