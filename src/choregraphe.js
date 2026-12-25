// Le chorégraphe : assemble des techniques en enchaînements, contres et exécutions.
// Il place les pieds, règle la distance à chaque impact et fait jouer à la statue la réaction exacte de chaque coup.
import{compiler}from'./corps.js';import{GARDES}from'./mouvements.js';
const cl=(x,a,b)=>Math.max(a,Math.min(b,x));
// ---------------------------------------------------------------- appuis de la statue
const LIBRE={ml:[.30,-.60,.40],mr:[.30,-.60,.40]};
export const APPUIS={
 debout:{c:[0,-.08,-.03],pl:[.17,0,.10,14,0],pr:[.17,0,-.12,22,0]},
 genou:{c:[0,-.47,-.02],pl:[.17,0,.34,10,0],pr:[.15,.02,-.50,8,74]},
 genoux:{c:[0,-.60,-.06],pl:[.16,0,-.42,8,72],pr:[.16,0,-.40,8,72]},
 dos:{c:[0,-.87,-.10],b:[-80,0,0],t:[-8,0,0],h:[-14,0,0],pl:[.17,.03,.64,14,-16],pr:[.18,.02,.42,24,0],ml:[.70,-.34,.14],mr:[.66,-.40,.18]},
 ventre:{c:[0,-.88,.04],b:[84,0,0],t:[-4,0,0],h:[-24,0,0],pl:[.14,.03,-.62,6,72],pr:[.17,.03,-.56,14,72],ml:[.50,.20,.30],mr:[.62,-.10,.34]}};
// ---------------------------------------------------------------- réactions : [au choc, une fois l'élan passé, nouvel appui]
const R=(b,t,h,c,ml,mr)=>({b,t,h,c,ml,mr});
export const REAC={
 taille_g:[R([0,-10,4],[4,-36,15],[0,-34,14],[.05,-.03,-.06],[.60,-.20,.30],[.34,-.62,.40]),R([0,-4,2],[8,-18,7],[-4,-8,4],[.02,-.02,-.03],[.40,-.45,.40],[.32,-.62,.38])],
 taille_d:[R([0,12,-4],[4,38,-16],[0,36,-14],[-.06,-.03,-.06],[.34,-.55,.50],[.76,-.08,.18]),R([0,4,-2],[8,18,-7],[-4,8,-4],[-.02,-.02,-.03],[.32,-.58,.44],[.50,-.36,.34])],
 montante_g:[R([-8,-10,5],[-24,-28,15],[-26,-22,14],[.05,.04,-.10],[.80,.34,.14],[.55,-.24,-.04]),R([-4,-4,2],[-10,-14,7],[-10,-6,4],[.02,-.02,-.06],[.56,-.10,.30],[.46,-.42,.16])],
 montante_d:[R([-8,10,-5],[-24,28,-15],[-26,22,-14],[-.05,.04,-.10],[.55,-.24,-.04],[.80,.34,.14]),R([-4,4,-2],[-10,14,-7],[-10,6,-4],[-.02,-.02,-.06],[.46,-.42,.16],[.56,-.10,.30])],
 descend_g:[R([8,-8,4],[46,-28,16],[26,-14,10],[.06,-.18,-.02],[.34,-.94,.26],[.40,-.78,.40]),R([4,-4,2],[32,-14,8],[6,0,0],[.03,-.12,-.03],[.32,-.90,.30],[.36,-.74,.42])],
 descend_d:[R([8,8,-4],[46,28,-16],[26,14,-10],[-.06,-.18,-.02],[.40,-.78,.40],[.34,-.94,.26]),R([4,4,-2],[32,14,-8],[6,0,0],[-.03,-.12,-.03],[.36,-.74,.42],[.32,-.90,.30])],
 fendu:[R([10,0,0],[52,0,0],[34,0,0],[0,-.20,-.02],[.34,-.90,.30],[.34,-.90,.30]),R([4,0,0],[34,0,0],[8,0,0],[0,-.13,-.03],[.32,-.84,.36],[.32,-.84,.36])],
 estoc:[R([10,0,0],[42,0,0],[30,0,0],[0,-.07,-.18],[-.04,-.38,.60],[-.04,-.38,.60]),R([8,0,0],[34,0,0],[12,0,0],[0,-.08,-.14],[-.02,-.38,.60],[-.02,-.38,.60])],
 gorge:[R([-6,0,0],[-14,0,0],[-36,0,0],[0,-.02,-.12],[.02,.08,.52],[.02,.08,.52]),R([0,0,0],[4,0,0],[-26,0,0],[0,-.05,-.08],[.02,.06,.50],[.02,.06,.50])],
 recul:[R([12,0,0],[52,0,0],[30,0,0],[0,-.08,-.26],[.02,-.20,.94],[.02,-.20,.94]),R([4,0,0],[26,0,0],[4,0,0],[0,-.10,-.10],[.26,-.40,.66],[.26,-.40,.66])],
 menton:[R([-10,0,0],[-30,4,0],[-40,0,0],[0,.05,-.12],[.62,.10,.30],[.62,.06,.30]),R([-2,0,0],[-8,0,0],[-14,0,0],[0,-.02,-.08],[.50,-.30,.38],[.50,-.30,.38])],
 tete_g:[R([0,-8,4],[6,-28,16],[4,-44,24],[.05,-.03,-.04],[.40,-.45,.40],[.34,-.60,.40]),R([0,-3,2],[10,-12,6],[2,-14,8],[.02,-.03,-.03],[.36,-.54,.40],[.32,-.62,.40])],
 tete_d:[R([0,8,-4],[6,28,-16],[4,44,-24],[-.05,-.03,-.04],[.34,-.60,.40],[.40,-.45,.40]),R([0,3,-2],[10,12,-6],[2,14,-8],[-.02,-.03,-.03],[.32,-.62,.40],[.36,-.54,.40])],
 marteau:[R([14,0,0],[56,8,-3],[42,8,-4],[0,-.20,-.03],[.36,-.90,.22],[.36,-.90,.22]),R([4,0,0],[30,2,0],[10,0,0],[0,-.11,-.03],[.32,-.76,.38],[.32,-.76,.38])],
 front:[R([-10,0,0],[-26,0,0],[-36,0,0],[0,-.08,-.16],[.54,-.06,.50],[.54,-.06,.50]),R([0,0,0],[6,0,0],[-10,0,0],[0,-.09,-.08],[.40,-.40,.48],[.40,-.40,.48])],
 genou_ventre:[R([14,0,0],[54,0,0],[26,0,0],[0,.05,-.16],[.0,-.40,.66],[.0,-.40,.66]),R([8,0,0],[40,0,0],[14,0,0],[0,-.05,-.12],[.02,-.42,.60],[.02,-.42,.60])],
 jambe:[R([10,12,-6],[34,14,-10],[10,-6,4],[-.05,-.10,.02],[.60,-.50,.50],[.50,-.70,.40]),R([8,4,-2],[28,4,-2],[4,0,0],[0,0,0],[.36,-.70,.50],[.30,-.86,.30]),'genou'],
 tombe_genoux:[R([-6,0,0],[10,0,0],[14,0,0],[0,.10,0],[.36,-.40,.50],[.36,-.40,.50]),R([-6,0,0],[4,0,0],[-14,0,0],[0,0,0],[.34,-.60,.40],[.34,-.60,.40]),'genoux'],
 balaye:[R([-44,0,14],[16,0,0],[20,0,0],[.04,-.30,-.10],[.80,.10,.30],[.80,.10,.30]),null,'dos'],
 renverse:[R([-50,0,0],[-6,0,0],[-10,0,0],[0,-.34,-.24],[.60,.0,.60],[.60,.0,.60]),null,'dos'],
 face_sol:[R([50,0,0],[26,0,0],[10,0,0],[0,-.36,.10],[.50,-.10,.70],[.50,-.10,.70]),null,'ventre'],
 releve:[R([-6,0,0],[-14,0,0],[-24,0,0],[0,.02,-.04],[.12,-.10,.62],[.12,-.10,.62]),R([0,0,0],[2,0,0],[-18,0,0],[0,-.02,-.02],[.10,-.06,.62],[.10,-.06,.62]),'debout'],
 tenu:[R([0,0,0],[8,0,0],[-8,0,0],[0,-.03,-.03],[-.06,-.06,.64],[-.06,-.06,.64]),R([0,0,0],[6,0,0],[-12,0,0],[0,-.03,-.02],[-.06,-.04,.64],[-.06,-.04,.64])],
 fige:[R([0,-2,1],[2,-14,5],[-2,-10,4],[.01,0,0],null,null),R([0,-2,1],[2,-16,6],[-6,-12,4],[.01,0,0],null,null)],
 choc_sol:[null,null]};
const DEV={ // bras de la statue rejetés par la parade
 g:R([-4,26,-6],[-6,34,-12],[-10,28,-8],[-.05,-.02,-.05],[.10,.30,.72],[.86,.36,.06]),d:R([-4,-26,6],[-6,-34,12],[-10,-28,8],[.05,-.02,-.05],[.86,.36,.06],[.10,.30,.72]),
 h:R([-8,0,0],[-20,0,0],[-16,0,0],[0,0,-.08],[.56,.62,.10],[.56,.62,.10]),b:R([10,0,0],[36,0,0],[-6,0,0],[0,-.12,.08],[.10,-.70,.70],[.10,-.70,.70])};
export const FRAPPE=[{b:[8,0,0],t:[16,0,0],h:[-10,0,0],ml:[-.02,.30,.66],mr:[-.02,.30,.66],c:[0,-.12,.06]},{b:[14,0,0],t:[24,0,0],h:[-12,0,0],ml:[-.06,.02,.80],mr:[-.06,.02,.80],c:[0,-.16,.10]}];
// ---------------------------------------------------------------- appuis des combattants : devant, derrière
const PIEDS={brother:{L:[[.14,0,.32,6,0],[.16,0,-.28,28,18]],R:[[.15,0,.30,10,0],[.17,0,-.30,44,18]]},kitsune:{L:[[.02,0,.36,2,0],[.04,0,-.26,30,26]],R:[[.04,0,.40,2,0],[.06,0,-.26,46,26]]},cuman:{L:[[.17,0,.30,18,0],[.17,0,-.26,30,20]],R:[[.16,0,.30,16,0],[.17,0,-.24,40,20]]}};
const BASE={brother:{el:[.8,-.65,-.1],er:[.9,-.4,-.4],mr:[.12,-.38,.44],or:[[-.38,.0,.93],[0,1,0]],ml:[.20,-.30,.60],ol:[[-.35,-.50,.80],[-.25,.80,.50]],k:[4]},
 kitsune:{er:[.45,-.2,-.9],el:[.55,-.3,-.7],deux:[1],rg:[1],ml:[-.2,-.6,.3],g:[0],k:[6]},cuman:{er:[.65,-.5,-.5],el:[.9,-.1,-.5],ml:[.30,-.50,.34],ol:[[0,-.5,.85],[0,.85,.5]],mr:[.34,-.30,.34],or:[[-.1,.35,.9],[.40,.75,-.50]],g:[0],k:[5]}};
// correction mesurée : la main (ou le pied) et le bassin descendent ou se décalent pour toucher juste
const ajuste=(p,x,q,f)=>{if(!q||!(q[2]||q[3]))return;const y=q[2]*f,dx=q[3]*f,m=x.main;if(p.c)p.c=[p.c[0]+(m?0:dx),Math.max(-.62,p.c[1]+y*(m?m[0]=='p'?.15:.45:1)),p.c[2]];if(m&&p[m])p[m]=[p[m][0]+(m[1]=='l'?-dx:dx),p[m][1]+y*(m[0]=='p'?.85:.55),...p[m].slice(2)]};
const RETARD=.020; // l'arme a une masse : elle arrive un instant après la main
/** lib : techniques ; S : suite de noms ; o.genre : combo, contre ou exec. */
export function composer(nom,lib,S,o={}){
 const q=S.map(n=>{const x=lib[n];if(!x)throw new Error(`${nom} : technique inconnue ${n}`);return x}),K=[],EV=[],HI=[],seg=[],P=PIEDS[nom];let t=0,Z=0,cap=0,X=0,D=q[0].d+(o.genre=='contre'?.12:.34);const F={L:P.L[0][2],R:P.R[1][2]};const D0=D;
 K.push([0,{de:nom,...(nom=='kitsune'&&o.genre!='combo'?{}:{})}]);
 q.forEach((x,i)=>{const deb=t,iH=x.k.findIndex(k=>k[2]),Zc=D-x.d+(o.j?.[HI.length]?.[0]||0),av=Zc-Z,cote=x.a||(F.L>F.R?'R':'L'),z0=Z;let cum=0;const tot=x.k.slice(0,iH+1).reduce((s,k)=>s+k[0],0);
  x.k.forEach(([dt,p0,ev],j)=>{t+=dt;cum+=dt;const p={...(j?{}:BASE[nom]),...(x.u&&!j&&nom=='kitsune'?{deux:[0],...(x.u==2?{rg:[0]}:{})}:{}),...p0};ajuste(p,x,ev?o.j?.[HI.length]:j&&x.k[j-1][2]?o.j?.[HI.length-1]:x.k[j+1]?.[2]?o.j?.[HI.length]:0,ev?1:.6);delete p.hx;delete p.tour;delete p.x;
   if(j<=iH){const f=j==iH?1:(cum/tot)**1.5*.55;Z=z0+av*f}else if(j>iH&&x.k[j][2]){Z=D-x.d+(o.j?.[HI.length]?.[0]||0)}
   if(p0.x!==undefined)X=p0.x;if(p0.z)Z+=p0.z;if(p0.tour!==undefined)cap+=p0.tour;p.w=[X,Z,cap];
   if(!p0.h){const y=(p.b?.[1]||0)+(p.t?.[1]||0),xx=(p.b?.[0]||0)+(p.t?.[0]||0);p.h=[cl(-xx*.78+(p0.hx||0),-46,30),cl(-y*.94,-66,66),0]}
   // pieds : celui qui avance se pose devant, l'autre reste planté tant qu'il peut suivre
   let an='';for(const e of'LR'){const k=e=='L'?'pl':'pr';if(p0[k]){F[e]=Z+p0[k][2];continue}if(p0.tour){const f=P[e][e==cote?0:1];p[k]=[f[0]+.02,f[1],f[2]*.4,f[3],22];F[e]=Z+f[2]*.4;continue}const r=F[e]-Z;let f=null;if(j==iH&&e==cote&&(av>.10||x.k[j-1]?.[1]['p'+(e=='L'?'l':'r')]))f=P[e][0];else if(x.k[j-1]?.[1].tour)f=P[e][e==cote?0:1];else if(r<-.46)f=P[e][1];else if(r>.52)f=P[e][0];if(f){p[k]=[...f];F[e]=Z+f[2]}else an+=e}
   if(an&&!p0.saut)p.ancre=an;else if(an)for(const e of an){const k=e=='L'?'pl':'pr',f=P[e][F[e]>Z?0:1];p[k]=[...f];F[e]=Z+f[2]}delete p.saut;if((ev||j&&x.k[j-1][2])&&x.l)p.tr=1;K.push([+t.toFixed(4),p]);
   if(ev){const te=t+(o.j?.[HI.length]?.[1]??(x.l?RETARD:-.004));HI.push({t:te,D,ev,n:S[i]});const[ty,z,d,f]=ev;EV.push([+te.toFixed(4),ty,z,d,f,x.l?1:0]);D+=ev[5]||0;if(x.son)EV.push([+(t-.003).toFixed(4),x.son])}
  });t+=x.fin??.03;seg.push([+deb.toFixed(4),+t.toFixed(4)])});
 const der=HI[HI.length-1],fin=t;let br=0;if(o.genre!='combo'){br=+(der.t+(o.brise??.004)).toFixed(4);const dv=der.ev[2],lam=o.plan!==null&&lib[der.n].l&&der.ev[4]!='choc_sol'&&(Math.abs(dv[0])>.3||dv[1]<0);EV.push([br,'brise',der.ev[1],o.plan===null?[0,.3,0]:dv,1,lam?1:0])}
 K.push([+(Math.max(t,br)+.26).toFixed(4),{de:nom,w:[X,Z,cap],ancre:''}]);K.push([+(Math.max(t,br)+.5).toFixed(4),{de:nom,w:[X,Z,cap]}]);
 // ---- la statue
 const vk=[];let ap=o.debut=='debout'||o.genre!='exec'?'debout':'genou',cur=o.genre=='contre'?null:ap=='genou'?R([8,0,0],[30,0,0],[22,0,0],[0,0,0],[.18,-.55,.62],[.26,-.92,.18]):R([0,0,0],[8,0,0],[-6,0,0],[0,.02,.02],[.24,-.76,.34],[.24,-.76,.34]);
 const pose=(d,r)=>{const A=APPUIS[ap],s={de:'statue',w:[0,d,180],...A};if(ap=='dos'||ap=='ventre')return{...s,...(r||{})};if(!r)return s;const k=ap=='debout'?1:.55;return{...s,b:r.b,t:r.t,h:r.h,c:[A.c[0]+r.c[0],A.c[1]+r.c[1]*k,A.c[2]+r.c[2]*k],...(r.ml?{ml:r.ml}:LIBRE),...(r.mr?{mr:r.mr}:{})}};
 if(o.genre=='contre'){vk.push([0,{...pose(D0),...FRAPPE[0],de:'statue'}]);vk.push([Math.max(.02,HI[0].t-.004),{...pose(D0-.02),...FRAPPE[1]}])}else vk.push([0,pose(D0,cur)]);
 if(!o.seul)HI.forEach((h,i)=>{const[ty,z,d,f,re,dd]=h.ev,suiv=HI[i+1]?.t??9e9,g=(a,b)=>Math.min(a,suiv-b);if(vk[vk.length-1][0]<h.t-.012&&cur)vk.push([h.t,pose(h.D,cur)]);
  if(ty=='parade'){cur=DEV[re]||DEV.h;vk.push([g(h.t+.05,.02),pose(h.D+(dd||0)*.6,cur)]);if(suiv>h.t+.16){vk.push([g(h.t+.15,.01),pose(h.D+(dd||0),{...cur,t:cur.t.map(a=>a*.6),c:cur.c.map(a=>a*.8)})])}return}
  const r=REAC[re];if(!r)throw new Error('réaction '+re);
  if(re=='choc_sol'){const A=APPUIS[ap],n=ap=='dos'?1:-1;vk.push([g(h.t+.04,.02),{...pose(h.D),c:[A.c[0],A.c[1]-.02,A.c[2]],t:[A.t[0]+26*n,0,0],h:[A.h[0]+34*n,0,0],ml:[.60,.06,.40],mr:[.60,.02,.40]}]);vk.push([g(h.t+.20,.01),pose(h.D+(dd||0))]);cur=null;return}
  const ch=r[2]&&r[2]!=ap;if(!r[1]){const p=pose(h.D+(dd||0)*.4,r[0]);p.c=r[0].c;p.b=r[0].b;vk.push([g(h.t+.10,.05),p]);ap=r[2];cur=null;vk.push([g(h.t+.30,.01),pose(h.D+(dd||0))]);return}
  vk.push([g(h.t+.052,.03),pose(h.D+(dd||0)*.45,r[0])]);if(ch)ap=r[2];cur=r[1];vk.push([g(h.t+(ch?.22:.19),.01),pose(h.D+(dd||0),cur)])});
 vk.push([+(Math.max(t,br)+.5).toFixed(4),{...vk[vk.length-1][1]}]);const mono=vk.filter((a,i)=>!i||a[0]>vk[i-1][0]+.0005).map(([a,p])=>[+a.toFixed(4),p]);
 const c={dur:K[K.length-1][0],dist:D0,k:K,ev:EV.sort((a,b)=>a[0]-b[0]),v:mono,seg,titre:o.titre,genre:o.genre,reel:1,brise:br,lame:nom=='brother'?'L':'R',carte:t=>t,tours:q.map(x=>x.k.some(k=>k[1].tour)),impacts:HI.map((h,i)=>[h.t,h.n,h.ev[0],h.t-(o.j?.[i]?.[1]??(lib[h.n].l?RETARD:-.004)),h.ev[4]])};compiler(c,GARDES);c.V=compiler({k:c.v},GARDES);return c}
