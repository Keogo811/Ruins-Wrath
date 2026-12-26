// Murs percés : tout ce qui se dresse entre la caméra et le combattant, ou que la caméra traverse, s'efface en trame.
// Chaque maille du décor porte un attribut « perce » ; la passe de contours lit le même, si bien que les traits s'effacent aussi.
import * as T from 'three';
/** pH : le combattant vu de la caméra ; pK : largeur de la percée (0 : aucune). */
export const PERC={pH:{value:new T.Vector3(0,0,-9)},pK:{value:0},/** 1 pendant une scène : la percée s'élargit et n'épargne plus les faces plates. */pS:{value:0}};
const V=`attribute float perce;varying float vPc;varying vec3 vPe;`,F=`varying float vPc;varying vec3 vPe;uniform vec3 pH;uniform float pK,pS;
float tr2(vec2 a){a=floor(a);return fract(a.x*.5+a.y*a.y*.75);}float trame(vec2 a){return tr2(.25*a)*.0625+tr2(.5*a)*.25+tr2(a);}`,
 C=`if(vPc>.5&&pK>0.){vec3 p=vPe,up=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz),ng=normalize(cross(dFdx(p),dFdy(p)));float t=dot(p,pH)/dot(pH,pH),u=clamp(t,0.,1.),R=mix(1.15,1.65,u)*pK*(1.+.45*pS),c=t<.9?1.-smoothstep(R*.87,R,length(p-pH*u)):0.;c=max(c,1.-smoothstep(.8,1.05,length(p)));
 /* un sol ou une marche plus bas que la poitrine ne cache rien : il reste plein */if(pS<.5&&abs(dot(ng,up))>.8&&dot(p-pH,up)<0.)c=0.;if(c*1.04>trame(gl_FragCoord.xy))discard;}`;
/** Passe de contours : l'intérieur des volumes percés n'y laisse aucun trait. */
export const patronTraits=q=>{patron(q);q.fragmentShader=q.fragmentShader.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(vPc>.5&&!gl_FrontFacing)discard;')};
export function patron(q){Object.assign(q.uniforms,PERC);q.vertexShader=q.vertexShader.replace('void main() {',V+'\nvoid main() {').replace('#include <project_vertex>','#include <project_vertex>\nvPc=perce;vPe=mvPosition.xyz;');q.fragmentShader=q.fragmentShader.replace('void main() {',F+'\nvoid main() {').replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\n'+C)}
const fait=new WeakSet();
/** Rend perçable tout un groupe. `userData.plein` : jamais (sols, dalles). */
export function percer(g){g.traverse(o=>{if(!o.isMesh||o.userData.plein)return;const m=o.material;if(!m.isMeshToonMaterial&&!m.isMeshBasicMaterial)return;const b=o.geometry;if(!b.attributes.perce)b.setAttribute('perce',new T.BufferAttribute(new Float32Array(b.attributes.position.count).fill(1),1));if(fait.has(m))return;fait.add(m);const a=m.onBeforeCompile,cle=m.customProgramCacheKey();m.onBeforeCompile=(q,r)=>{a.call(m,q,r);patron(q)};m.customProgramCacheKey=()=>'percé'+cle})}
