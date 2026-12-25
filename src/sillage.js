// Le sillage de Red Kitsune : elle est déjà ailleurs, et l'air garde un instant des traits rouges à sa place.
import * as T from 'three';
const V=()=>new T.Vector3(),N=26,VIE=.34,COTES=[['head','foot_R'],['wrist_L','wrist_R']];
export class Sillage{
 constructor(groupe,c='#ff2016'){this.h=[];this.o=COTES.map((_,i)=>{const g=new T.BufferGeometry(),I=[];g.setAttribute('position',new T.BufferAttribute(new Float32Array(N*6),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(N*4),2));for(let i=0;i<N-1;i++)I.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);g.setIndex(I);
  const o=new T.Mesh(g,new T.ShaderMaterial({side:T.DoubleSide,transparent:true,depthWrite:false,uniforms:{c:{value:new T.Color(c).multiplyScalar(8)},s:{value:i*17+3},n:{value:i?9:24}},vertexShader:'varying vec2 u;varying float z;void main(){u=uv;vec4 m=modelViewMatrix*vec4(position,1.);z=-m.z;gl_Position=projectionMatrix*m;}',
   // u.x : âge ; u.y : place dans la hauteur. Chaque trait a sa longueur et s'amincit vers la fin
   fragmentShader:`uniform vec3 c;uniform float s,n;varying vec2 u;varying float z;float h(float x){return fract(sin(x*91.7+s)*43758.5);}void main(){float y=u.y*n,l=floor(y),r=h(l),f=abs(fract(y)-.5)*2.,L=.25+.75*r;if(h(l+40.)<.34||u.x>L)discard;float e=(1.-u.x/L)*(.30+.62*h(l+9.));if(f>e*smoothstep(1.1,3.,z)||u.x<.03)discard;gl_FragColor=vec4(mix(c,c*vec3(.55,.30,.30),u.x),1.);}`}));o.frustumCulled=false;o.visible=false;groupe.add(o);return o});this.d=null}
 /** k : l'acteur ; force : dessiner même s'il ne va pas vite ; seuil : vitesse à partir de laquelle l'air se marque. */
 maj(k,dt,force,seuil=11.5){const H=this.h;for(const q of H)q.t+=dt;while(H.length&&H[H.length-1].t>VIE)H.pop();if(k&&dt>0){const r=k.os('spine03'),v=this.d?r.distanceTo(this.d)/dt:0;if(this.d&&r.distanceTo(this.d)>3)H.length=0;this.d=r;if((force||v>seuil)&&v>4){H.unshift({t:0,p:COTES.map(([a,b])=>[k.os(a),k.os(b)])});if(H.length>N)H.pop()}}
  const on=H.length>2;this.o.forEach((o,i)=>{o.visible=on;if(!on)return;const P=o.geometry.attributes.position,U=o.geometry.attributes.uv;for(let j=0;j<N;j++){const q=H[Math.min(H.length-1,j)],[a,b]=q.p[i],t=j<H.length?q.t/VIE:1;P.setXYZ(j*2,a.x,a.y+(i?0:.08),a.z);P.setXYZ(j*2+1,b.x,b.y,b.z);U.setXY(j*2,t,1);U.setXY(j*2+1,t,0)}P.needsUpdate=U.needsUpdate=true})}
 vider(){this.h.length=0;this.d=null;for(const o of this.o)o.visible=false}}
