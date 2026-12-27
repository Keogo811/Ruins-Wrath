// La présence des plus grands : une flamme noire qui colle au corps et monte, et des lambeaux qu'ils laissent derrière eux.
// Le corps est redessiné à l'envers, gonflé et déchiqueté vers le haut : on ne voit que ce qui dépasse, donc jamais ses gestes cachés.
import * as T from 'three';import{Sillage}from'./sillage.js';import{PERC}from'./percer.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),TOUS=new Set();
const BR=`float hh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float nn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
export const flamme=(c='#ff1a10',o={})=>new T.ShaderMaterial({side:T.BackSide,transparent:true,depthWrite:false,uniforms:{...PERC,t:{value:0},k:{value:0},e:{value:o.e||1},c:{value:new T.Color(c).multiplyScalar(8)},vent:{value:V()}},vertexShader:`#include <common>
 #include <skinning_pars_vertex>
 uniform float t,k,e;uniform vec3 vent;varying float f;varying vec3 q,vPe;${BR}
 void main(){vec3 transformed=position,objectNormal=normal;
 #include <skinbase_vertex>
 #include <skinnormal_vertex>
 #include <skinning_vertex>
 vec4 p=modelMatrix*vec4(transformed,1.);vec3 n=normalize(mat3(modelMatrix)*objectNormal);float T=floor(t*14.)/14.;q=p.xyz/e;
 float a=nn(q*vec3(6.5,1.5,6.5)-vec3(0.,T*3.6,0.)),b=nn(q*vec3(15.,3.2,15.)-vec3(3.,T*5.2,1.));f=smoothstep(.42,.90,a*.72+b*.36);
 float l=length(n.xz);p.xyz+=(n*(.030+.085*f)+(vec3(0.,1.,0.)*(.30+.35*max(n.y,0.)+.25*l)+vent)*f*f*.85)*e*k;/* reculée dans la profondeur : elle entoure le corps, elle ne passe jamais devant */vec4 v=viewMatrix*p;vPe=v.xyz;gl_Position=projectionMatrix*v;v.z-=.75*e;vec4 w=projectionMatrix*v;gl_Position.z=w.z/w.w*gl_Position.w;}`,
 fragmentShader:`uniform vec3 c,pH;uniform float pK,pS;varying float f;varying vec3 vPe;void main(){if(pK>0.&&pS<.5){float t=clamp(dot(vPe,pH)/dot(pH,pH),0.,1.);if(t<.985&&length(vPe-pH*t)<mix(1.15,1.65,t)*pK)discard;}gl_FragColor=vec4(f>.90&&f<.965?c:f>.80&&f<.9?c*vec3(.030,.012,.012):vec3(.0030,.0024,.0040),1.);}`});
/** En qualité légère, pas de flammes : le corps n'est dessiné qu'une fois. */export const aura={leger:false};
export class Halo{
 /** k : l'acteur ; o : {c couleur, e taille des flammes, filets : paires d'os, vie, seuil : vitesse où l'air se déchire} */
 constructor(k,fxg,m,o={}){this.k=k;this.m=m;this.o=o;this.mat=flamme(o.c,o);this.L=[];this.but=1;this.v=0;this.fort=0;this.der=null;this.vent=V();
  const S=[];k.g.traverse(q=>{if((q.isSkinnedMesh||o.fixe&&q.isMesh)&&!q.ombre&&(!o.sauf||!o.sauf.test(q.nom||q.name))&&q.geometry.attributes.position.count>(o.mini||180))S.push(q)});
  for(const q of S){let s;if(q.isSkinnedMesh){s=new T.SkinnedMesh(q.geometry,this.mat);s.bind(q.skeleton,q.bindMatrix)}else s=new T.Mesh(q.geometry,this.mat);s.position.copy(q.position);s.quaternion.copy(q.quaternion);s.scale.copy(q.scale);s.ombre=true;s.frustumCulled=false;s.castShadow=s.receiveShadow=false;s.visible=false;q.parent.add(s);this.L.push(s)}
  this.si=(o.filets||[]).length?new Sillage(fxg,o.c||'#ff1a10',{cotes:o.filets,vie:o.vie||.55,noir:1,n:o.n||[6,4,3]}):null;TOUS.add(this)}
 maj(dt,t){const k=this.k,on=!aura.leger&&k.g.visible&&k.vivant!==false&&!(k.fige);this.v+=((on?this.but:0)-this.v)*(1-Math.exp(-(on?3:9)*dt));this.fort*=Math.exp(-2.4*dt);const vu=this.v>.02&&k.g.visible&&!(k.vis<.9),u=this.mat.uniforms;u.t.value=t;u.k.value=this.v*(1+1.3*this.fort);
  if(vu){if(this.der&&dt>0){const d=V().subVectors(this.der,k.pos).divideScalar(dt).setY(0).clampLength(0,14).multiplyScalar(.10);this.vent.lerp(d,1-Math.exp(-7*dt))}(this.der??=V()).copy(k.pos);u.vent.value.copy(this.vent)}else this.der=null;
  for(const s of this.L){s.visible=vu;if(vu)this.m.caches.push(s)}
  /* au repos de l'aura, en plein combat : des lambeaux courts, et plus de grand drap de la tête aux pieds */if(this.si){const bas=this.but<.5;this.si.vie=bas?.22:this.o.vie||.55;this.si.maj(on?k:null,dt,!!this.force,(this.o.seuil||3.2)*(bas?1.9:1));if(bas&&this.si.o.length>1)this.si.o[0].visible=false}}
 vider(){this.v=0;this.si?.vider();for(const s of this.L)s.visible=false}}
export const majHalos=(dt,t)=>{for(const h of TOUS)h.maj(dt,t)};
export const viderHalos=()=>{for(const h of TOUS)h.vider()};
