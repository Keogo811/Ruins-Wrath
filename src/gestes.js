// Écrire un coup comme on le pense : où va le poids, où vont les appuis, où passe la lame. Le reste (poignet, regard, pieds posés) se déduit.
const nz=v=>{const l=Math.hypot(...v)||1;return v.map(x=>x/l)},dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],D=Math.PI/180;
/** Direction des doigts : le prolongement de l'avant-bras, ramené d'équerre sur le manche. */
export function doigts(m,L,pole){const l=nz(L),d=Math.min(.999,Math.hypot(...m)),n=nz(m),p=nz(pole),q=dot(p,n),pp=nz(p.map((x,i)=>x-n[i]*q)),h=Math.sqrt(Math.max(0,.25-d*d/4)),a=m.map((x,i)=>x/2-pp[i]*h),k=dot(a,l);const f=a.map((x,i)=>x-l[i]*k);return Math.hypot(...f)<.05?[0,-.7,.7]:nz(f)}
/** Pied donné dans la scène [x, z, angle, hauteur, pointe] → pied dans le repère du corps. */
const pied=(f,w,m)=>{const c=Math.cos(w[2]*D),s=Math.sin(w[2]*D),x=f[0]-w[0],z=f[1]-w[1];return[(x*c-z*s)*m,f[3]||0,x*s+z*c,(f[2]??10)-w[2]*m,f[4]||0,f[5]||0,f[6]||0]};
/**
 * o : w place [x,z,tour] · y torsion (ou by/ty séparés) · inc penché · cote roulis · bas flexion · cz/cx poids · G/D appuis dans la scène
 *     m main droite, L lame, po coude · g main gauche (sinon sur la poignée), gL direction de sa paume · hy/hp regard
 */
export function pose(o,base){const r={},w=o.w||base.w||[0,0,0],y=o.y??0,by=o.by??y*.48,ty=o.ty??y*.52,inc=o.inc??6,co=o.cote||0;r.w=w;r.b=[inc*.42,by,co*.5];r.t=[inc*.58,ty,co*.5];const l=Math.max(-78,Math.min(78,-(by+ty)*.9));r.h=[-inc*.72+(o.hp||0),l+(o.hy||0),-co*.5+(o.tete||0)];r.c=[o.cx||0,-(o.bas??.14),o.cz||0];
 r.pl=pied(o.G,w,1);r.pr=pied(o.D,w,-1);const po=o.po||[.9,-.6,-.2];if(o.main=='L'){const l=o.gL||[0,.4,.9],gp=o.gp||[.9,-.5,-.4];r.deux=[0];r.ml=o.m;r.el=po;r.ol=[o.d||doigts(o.m,o.L,po),nz(o.L)];r.mr=o.g;r.er=gp;r.or=[o.gd||doigts(o.g,l,gp),nz(l)];return r}r.mr=o.m;r.er=po;r.or=[o.d||doigts(o.m,o.L,po),nz(o.L)];if(o.g){r.deux=[0];r.ml=o.g;r.ol=[o.gd||doigts(o.g,o.gL||[0,.2,1],o.gp||[.8,-.5,-.3]),nz(o.gL||[0,.2,1])];r.el=o.gp||[.8,-.5,-.3]}else{r.deux=[1];r.el=o.gp||[.9,-.7,0]}return r}
/** Un geste : suite de temps clefs ; ce qui n'est pas redit (appuis, place) reste où il est. */
export function geste(touche,k,o={}){let m={...o.base};const H=[touche,...(o.ev||[]).map(e=>e[0])];const K=k.map(([t,q])=>{m={...m,cote:0,g:o.base?.g,gL:o.base?.gL,gp:o.base?.gp,gd:o.base?.gd,d:undefined,po:o.base?.po,by:undefined,ty:undefined,hy:0,hp:0,tete:0,cx:0,...q};if(q.y!==undefined){if(q.by===undefined)m.by=undefined;if(q.ty===undefined)m.ty=undefined}const p=pose(m,m);p.k=[H.some(h=>t>h-.13&&t<h+.04)?2.6:1];if(q.stop)p.stop=1;if(q.arme!==undefined)p.arme=q.arme;if(o.tr&&o.tr.some(([a,b])=>t>a&&t<=b))p.tr=1;return[t,p]});return{dur:k.at(-1)[0],touche,k:K,sain:1,...o}}
