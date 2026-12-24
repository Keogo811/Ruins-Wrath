// Moteur de rendu : aplats 90s, contours, brume, ciel en bandes et passage à l'encre.
import * as T from 'three';
const PRES=.08,LOIN=260;
export function moteur(cv){
 const r=new T.WebGLRenderer({canvas:cv,antialias:false,powerPreference:'high-performance'});r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.outputColorSpace=T.LinearSRGBColorSpace;r.info.autoReset=false;r.setClearColor(0,0);
 const s=new T.Scene(),cam=new T.PerspectiveCamera(56,1,PRES,LOIN),sens=new T.Vector3(.50,.80,-.36).normalize();
 const k=new T.DirectionalLight('#fff1e2',2.7);k.castShadow=true;k.shadow.mapSize.set(2048,2048);Object.assign(k.shadow.camera,{left:-13,right:13,top:13,bottom:-13,near:1,far:60});k.shadow.normalBias=.03;k.shadow.bias=-.0004;s.add(k,k.target);
 const f=new T.DirectionalLight('#ffe6d2',1.35),m=new T.DirectionalLight('#a9c6ff',.9);s.add(f,f.target,m,m.target,new T.HemisphereLight('#c8d6e0','#4a4650',1.45));
 const rt=new T.WebGLRenderTarget(4,4,{type:T.HalfFloatType,samples:4});rt.depthTexture=new T.DepthTexture(4,4,T.UnsignedIntType);const rn=new T.WebGLRenderTarget(4,4),nm=new T.MeshNormalMaterial({side:T.DoubleSide});
 const U={tc:{value:rt.texture},td:{value:rt.depthTexture},tn:{value:rn.texture},res:{value:new T.Vector2},w:{value:1},encre:{value:0},rouge:{value:0},froid:{value:0},ivp:{value:new T.Matrix4},cp:{value:new T.Vector3},shk:{value:new T.Vector2},sd:{value:new T.Vector3(-.42,.17,.89).normalize()}};
 const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1);qs.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({uniforms:U,depthTest:false,toneMapped:false,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`varying vec2 v;uniform sampler2D tc,td,tn;uniform vec2 res,shk;uniform float w,encre,rouge,froid;uniform mat4 ivp;uniform vec3 cp,sd;
 float ld(float d){return ${(PRES*LOIN).toFixed(4)}/(${LOIN.toFixed(1)}-d*${(LOIN-PRES).toFixed(4)});}
 float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
 vec3 ciel(vec3 rd){float el=rd.y;vec3 g=mix(vec3(.80,.56,.47),vec3(.42,.47,.52),smoothstep(-.02,.20,floor(el*34.)/34.));g=mix(g,vec3(.14,.21,.29),smoothstep(.12,.6,floor(el*30.)/30.));return mix(g,vec3(.96,.86,.74),step(.982,dot(rd,sd)));}
 void main(){vec2 uv=v+shk,px=w/res;float dr=textureLod(td,uv,0.).x,d=ld(dr);vec3 n0=textureLod(tn,uv,0.).xyz;float e=0.,ed=0.,mn=d;for(int i=0;i<4;i++){float s=i<2?1.:-1.;vec2 o=(i==0||i==2?vec2(s,0.):vec2(0.,s))*px;float q=ld(textureLod(td,uv+o,0.).x),q2=ld(textureLod(td,uv-o,0.).x);mn=min(mn,q);ed=max(ed,(q+q2-2.*d)/d);e=max(e,distance(n0,textureLod(tn,uv+o,0.).xyz));}
 vec4 wp=ivp*vec4(uv*2.-1.,dr*2.-1.,1.);float hy=wp.y/wp.w;vec4 w4=ivp*vec4(uv*2.-1.,1.,1.);vec3 rd=normalize(w4.xyz/w4.w-cp);bool sky=dr>.99999;float si=smoothstep(.010,.024,ed),l=sky?si:max(si,smoothstep(.45,.85,e)*.62);l*=1.-smoothstep(22.,70.,mn);if(hy<.03&&!sky)l=0.;
 vec4 r4=textureLod(tc,uv,0.);vec3 raw=r4.rgb,c=pow(max(raw,0.),vec3(.4545));if(sky)c=pow(max(raw,0.)+pow(ciel(rd),vec3(2.2))*(1.-clamp(r4.a,0.,1.)),vec3(.4545));else if(!sky)c=mix(c,mix(vec3(.66,.52,.49),vec3(.50,.47,.49),smoothstep(0.,30.,hy)),smoothstep(14.,105.,d)*.93);
 bool fxp=max(raw.r,max(raw.g,raw.b))>4.;if(fxp){c=pow(raw*.1,vec3(.4545));l=0.;}c=mix(c,mix(c*.28,vec3(.03,.035,.06),si),l);
 float gl=dot(c,vec3(.3,.59,.11));c=mix(c,mix(vec3(gl)*vec3(.62,.80,1.02),c,smoothstep(.10,.30,c.r-max(c.g,c.b))),froid*.75);
 if(encre>.5){float lu=dot(c,vec3(.3,.59,.11)),ro=smoothstep(.16,.32,c.r-max(c.g,c.b)*1.05)*(1.-l)*step(d,12.);float br=n(vec2(dot(v*res,vec2(.8,.6))*.012,dot(v*res,vec2(-.6,.8))*.13));float k=sky?step(.30+(br-.5)*.5,lu):step(.33+(br-.5)*.30,lu);vec2 q=v-.5;k*=1.-smoothstep(.30,.52,dot(q,q)*1.4+br*.24);c=mix(vec3(.02,.02,.03),vec3(.94,.92,.88),k*(1.-l));c=mix(c,vec3(.86,.04,.08),ro);}
 vec2 b=v-.5;c=mix(c,vec3(.55,.02,.04),rouge*smoothstep(.10,.42,dot(b,b)));gl_FragColor=vec4(c,1.);}`})));
 let ombres=true;const caches=[]; // décors estompés : absents de la passe de contours
 function taille(w,h,q){r.setPixelRatio(q);r.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();for(const t of[rt,rn])t.setSize(Math.round(w*q),Math.round(h*q));U.res.value.set(w*q,h*q);U.w.value=Math.max(1,h*q/900)}
 function rendre(centre,fx){k.target.position.copy(centre);const pas=26/2048*8;k.target.position.x=Math.round(centre.x/pas)*pas;k.target.position.z=Math.round(centre.z/pas)*pas;k.position.copy(k.target.position).addScaledVector(sens,30);
  const d=cam.getWorldDirection(new T.Vector3());f.target.position.copy(centre);f.position.copy(centre).addScaledVector(d,-6);f.position.y+=4;m.target.position.copy(centre);m.position.copy(centre).addScaledVector(d,6);m.position.y+=3;
  cam.updateMatrixWorld();U.cp.value.copy(cam.position);U.ivp.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse).invert();r.info.reset();
  fx.visible=false;for(const o of caches)o.visible=false;s.overrideMaterial=nm;r.shadowMap.autoUpdate=false;r.setRenderTarget(rn);r.render(s,cam);s.overrideMaterial=null;fx.visible=true;for(const o of caches)o.visible=true;r.shadowMap.autoUpdate=ombres;r.setRenderTarget(rt);r.render(s,cam);r.setRenderTarget(null);r.render(qs,qc)}
 return{r,s,cam,U,taille,rendre,caches,qualite(basse){if(basse==!ombres)return;ombres=!basse;k.castShadow=ombres;rt.samples=basse?0:4;rt.dispose()}}}
