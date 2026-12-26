// Matières et poses, partagées par les vues et la page.
import * as T from 'three';
const N=`float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float f3(vec3 p){return n3(p)*.5+n3(p*2.1+3.)*.3+n3(p*4.3+7.)*.2;}
`;
const G={ // couleur (c), rugosité (ro), relief (bp) ; w = usure des arêtes, q = position au repos
 tissu:`float fw=1.-smoothstep(.0008,.0022,length(fwidth(q)));float t=sin((q.x+q.y)*1500.)*sin((q.y-q.z)*1500.)*fw;c*=.72+.5*f3(q*16.)+.05*t;bp=.00022*t+.0016*f3(q*42.);`,
 soie:`c*=.86+.24*f3(q*9.);bp=.0010*f3(q*26.);`,
 metal:`float s=f3(q*38.),g=n3(q*vec3(210.,40.,210.));float e=smoothstep(.35,.8,w+s*.55-.2);c*=.7+.5*f3(q*13.);c=mix(c,vec3(.42,.43,.45),e*.75);float ry=smoothstep(.60,.72,f3(q*60.+4.))*smoothstep(.5,.62,f3(q*9.+2.));c=mix(c,vec3(.36,.36,.37),ry*.5);ro=mix(ro+.18*(g-.5),.32,e);me=mix(me,1.,e);bp=.0005*s;`,
 laque:`float s=f3(q*30.);float e=smoothstep(.62,1.,w+s*.5-.2);c*=.93+.12*s;c=mix(c,c*.45+vec3(.05),e*.6);ro+=.16*(s-.5);`,
 cuir:`float s=f3(q*70.);c*=.7+.55*s;c=mix(c,c*2.2+.02,smoothstep(.5,1.,w+s*.4-.2)*.5);ro+=.2*(s-.5);bp=.0012*s;`,
 gomme:`float s=f3(q*50.);c*=.8+.4*s;ro+=.25*(f3(q*17.)-.5);bp=.0003*s;`,
 bois:`float s=n3(q*vec3(40.,260.,260.));c*=.65+.6*s;`,
 poil:`float s=n3(q*vec3(620.,9.,620.));c*=.80+.30*s;bp=.0006*s;`,
 maille:`vec2 g=vec2(atan(q.x,q.z-.055)*19.,q.y*105.);g.x+=.5*floor(mod(g.y,2.));vec2 o=fract(g)-.5;float d=length(o),a=smoothstep(.20,.30,d)*smoothstep(.52,.42,d);float fw=1.-smoothstep(.15,.5,length(fwidth(g)));c*=mix(.62,.22+1.15*a,fw);bp=.0018*a*fw;`,
 fourrure:`float s=n3(q*vec3(300.,60.,300.));c*=.55+.75*s;`,
 cheveux:``};
export function habiller(X){X.traverse(o=>{if(!o.isMesh)return;o.castShadow=o.receiveShadow=true;o.frustumCulled=false;const m=o.material,k=m.userData.k;m.userData.base??=1;
  if(m.emissive.r+m.emissive.g>0){m.emissiveIntensity=1.;m.toneMapped=false;m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`#include <opaque_fragment>\n{float f=pow(max(dot(normalize(normal),normalize(vViewPosition)),0.),2.2);gl_FragColor.rgb=mix(vec3(.32,.0,.0),mix(vec3(.95,.02,.008),vec3(1.,.30,.13),smoothstep(.80,1.,f)),smoothstep(.12,.72,f));}`)};m.userData.lueur=1}
  if(!G[k])return;m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float _wear;varying float vW;varying vec3 vQ;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=_wear;vQ=position;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vW;varying vec3 vQ;float gBp;float gMe;float gRo;'+N)
    .replace('#include <color_fragment>',`#include <color_fragment>\n{vec3 q=vQ,c=diffuseColor.rgb;float w=vW,ro=roughness,me=metalness,bp=0.;${G[k]}diffuseColor.rgb=c;gBp=bp;gMe=me;gRo=ro;}`)
    .replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(gRo,.05,1.);').replace('#include <metalnessmap_fragment>','float metalnessFactor=gMe;')
    .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>\n{vec3 dx=dFdx(vViewPosition),dy=dFdy(vViewPosition);float a=dFdx(gBp),b=dFdy(gBp);vec3 r1=cross(dy,normal),r2=cross(normal,dx);float d=dot(dx,r1);vec3 g=sign(d)*(a*r1+b*r2);normal=normalize(abs(d)*normal+clamp(g,-abs(d)*.6,abs(d)*.6));}`)};m.customProgramCacheKey=()=>k})}
const V=a=>new T.Vector3(...a).normalize(),P=new T.Vector3,Q=new T.Quaternion;
/** pose : {aim:{os:[enfant,[dir],roulis]}, main:{L:{d,up,poing}}, rot:{os:[x,y,z]}, y} */
export function poser(X,p){if(!p)return;const H=X.userData.hand??X.children[0]?.userData.hand,B={},R={};X.updateMatrixWorld(true);X.traverse(o=>{if(o.isBone||o.name=='root')B[o.name]=o});for(const k in B)R[k]=B[k].getWorldPosition(new T.Vector3);
 const W={root:new T.Quaternion};const up=(k)=>{const o=B[k];if(W[k])return W[k];W[k]=(B[o.parent.name]?up(o.parent.name):new T.Quaternion).clone().multiply(o.quaternion);return W[k]};
 const setW=(k,q)=>{const pr=B[k].parent.name;B[k].quaternion.copy((B[pr]?up(pr):new T.Quaternion).clone().invert().multiply(q));W[k]=q.clone();for(const j in W)if(j!=k){let o=B[j].parent;while(o){if(o===B[k]){delete W[j];break}o=o.parent}}};
 const E=(a)=>new T.Quaternion().setFromEuler(new T.Euler(...a.map(x=>x*Math.PI/180),'YXZ'));
 if(p.rot)for(const k in p.rot){B[k].quaternion.copy(E(p.rot[k]));for(const j in W)delete W[j]}
 if(p.y)B.root.position.y+=p.y;if(p.x)B.root.position.x+=p.x;
 if(p.aim)for(const k in p.aim){const[c,d,r=0]=p.aim[k],a=R[c].clone().sub(R[k]).normalize(),t=V(d);setW(k,new T.Quaternion().setFromAxisAngle(t,r*Math.PI/180).multiply(new T.Quaternion().setFromUnitVectors(a,t)))}
 if(p.pieds)for(const e in p.pieds){const f=p.pieds[e],k='upperleg01_'+e,g='lowerleg01_'+e,n='foot_'+e;X.updateMatrixWorld(true);const h=B[k].getWorldPosition(new T.Vector3),t=new T.Vector3(f.x,R[n].y+(f.y||0),f.z),a=R[k].distanceTo(R[g]),b=R[g].distanceTo(R[n]),v=t.clone().sub(h),d=Math.min(v.length(),(a+b)*.9995);v.normalize();const c=(a*a+d*d-b*b)/(2*a*d),pl=V(f.genou||[e=='L'?.18:-.18,0,1]);pl.addScaledVector(v,-pl.dot(v)).normalize();const G=h.clone().addScaledVector(v,a*c).addScaledVector(pl,a*Math.sqrt(Math.max(0,1-c*c)));
  const aim=(o,c2,dir)=>{const a0=R[c2].clone().sub(R[o]).normalize(),q=new T.Quaternion().setFromUnitVectors(a0,dir.clone().normalize());q.premultiply(new T.Quaternion().setFromAxisAngle(dir.clone().normalize(),(f.yaw||0)*-.5*Math.PI/180));setW(o,q)};aim(k,g,G.clone().sub(h));aim(g,n,t.clone().sub(G));setW(n,new T.Quaternion().setFromEuler(new T.Euler((f.pointe||0)*Math.PI/180,(f.yaw||0)*Math.PI/180,0,'YXZ')))}
 if(p.main)for(const e in p.main){const h=H[e],m=p.main[e],M=(d,u)=>{d=V(d);u=V(u);u.addScaledVector(d,-u.dot(d)).normalize();return new T.Matrix4().makeBasis(d,u,new T.Vector3().crossVectors(d,u))};
  setW('wrist_'+e,new T.Quaternion().setFromRotationMatrix(M(m.d,m.up).multiply(M(h.d,h.up).transpose())));const ax=new T.Vector3().crossVectors(V(h.d),V(h.n)).normalize();
  for(let i=2;i<6;i++)(m.poing[i==2?0:1]).forEach((a,j)=>B[`finger${i}-${j+1}_${e}`].quaternion.setFromAxisAngle(ax,a*Math.PI/180));
  const u=V(h.up);(m.pouce||[[20,35],[0,30],[0,35]]).forEach(([a,b],j)=>B[`finger1-${j+1}_${e}`].quaternion.setFromAxisAngle(u,(e=='L'?-1:1)*-b*Math.PI/180).multiply(new T.Quaternion().setFromAxisAngle(ax,a*Math.PI/180)))}
 X.updateMatrixWorld(true)}

/** Matière du jeu : quatre aplats, reflet net sur le métal, éraflures, liseré de lumière. */
const GR=new T.DataTexture(new Uint8Array([52,52,118,172,255,255]),6,1,T.RedFormat);GR.needsUpdate=true;const GC=new T.DataTexture(new Uint8Array([112,112,176,226,255,255]),6,1,T.RedFormat);GC.needsUpdate=true;
const TON=new Map();
export function jeuMat(m){if(TON.has(m))return TON.get(m);const u=m.userData,k=u.k;let o;
 if(u.lueur||m.emissive.r+m.emissive.g>0)o=new T.MeshBasicMaterial({color:new T.Color(1.5,.045,.03)});
 else{const c=m.color.clone(),l=c.r*.3+c.g*.59+c.b*.11,g=l<.03?1.22:1.25;c.multiplyScalar(g).addScalar(.003);if(l>.6)c.set('#ffffff').lerp(m.color,.25);
  o=new T.MeshToonMaterial({color:c,vertexColors:true,gradientMap:l>.45?GC:GR,side:m.side});if(k=='poil'&&l>.6){o.emissive.set('#d9dde8');o.emissiveIntensity=.34}const poli=k=='poli',metal=!poli&&(m.metalness>.3||k=='laque'||k=='gomme'),us=k=='metal';
  o.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute float _wear;varying float vW;varying vec3 vQ;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=_wear;vQ=position;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vW;varying vec3 vQ;'+N).replace('#include <color_fragment>',`#include <color_fragment>
    {float a=dot(vColor.rgb,vec3(.333));vec3 q=vQ;diffuseColor.rgb/=max(vColor.rgb,vec3(.02));diffuseColor.rgb*=mix(${k=='poil'&&l>.6?'.80':'.42'},1.,smoothstep(.34,.40,a)*.45+smoothstep(.60,.66,a)*.55);
    ${us?'float e=step(.72,vW+n3(q*70.)*.45);float ry=step(.70,f3(q*vec3(34.,52.,34.)+4.))*step(.52,f3(q*8.+2.));diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*1.5+.085,max(e,ry*.8));':''}
    ${k=='tissu'?'diffuseColor.rgb*=1.-.16*step(.56,f3(q*vec3(20.,9.,20.)));':''}${k=='poil'||k=='fourrure'?'diffuseColor.rgb*=1.-.13*step(.55,n3(q*vec3(170.,5.,170.)));':''}
    ${k=='maille'?'vec2 g=vec2(atan(q.x,q.z-.055)*17.,q.y*92.);g.x+=.5*floor(mod(g.y,2.));vec2 o2=fract(g)-.5;float dd=length(o2);diffuseColor.rgb*=mix(.34,1.25,step(.24,dd)*step(dd,.46));':''}}`)
    .replace('#include <opaque_fragment>',`{vec3 nn=normalize(normal),vv=normalize(vViewPosition);float r=1.-max(dot(nn,vv),0.);vec3 ll=normalize(vec3(-.55,.5,-.35));outgoingLight+=diffuseColor.rgb*.75*step(.66,r)*step(.25,dot(nn,ll));
    ${poli?`vec3 n2=normalize(nn+(vec3(n3(vQ*26.),n3(vQ*26.+9.),n3(vQ*26.+17.))-.5)*.16);vec3 rr=inverseTransformDirection(reflect(-vv,n2),viewMatrix);float y=rr.y+.10*rr.x,ao=dot(vColor.rgb,vec3(.333));vec3 b=diffuseColor.rgb;vec3 re=mix(b*.46+vec3(.012,.010,.012),b*.16,step(-.22,y));re=mix(re,b*.74,step(.06,y));re=mix(re,b*1.5+.035,step(.42,y));re=mix(re,b*2.6+.26,step(.93,y));re*=mix(.40,1.,smoothstep(.30,.52,ao));float ec=step(.84,vW+n3(vQ*60.)*.10);re=mix(re,b*2.2+.12,ec*.9);float ra=step(.80,n3(vQ*vec3(24.,210.,24.)))*step(.60,n3(vQ*7.+3.));re=mix(re,re*1.5+.02,ra*.6);outgoingLight=mix(outgoingLight*.55,re,.80)*mix(.62,1.,step(.10,dot(outgoingLight,vec3(.333))/max(.02,dot(b,vec3(.333)))-.35));`:''}
    ${metal?'float sp=max(dot(nn,normalize(vv+normalize(vec3(.35,.75,.55)))),0.);outgoingLight+=(diffuseColor.rgb*.8+.06)*step('+(k=='laque'?'.985':'.972')+',sp);':''}}
    #include <opaque_fragment>`)};o.customProgramCacheKey=()=>'j'+k+metal+(l>.6)}
 TON.set(m,o);return o}
