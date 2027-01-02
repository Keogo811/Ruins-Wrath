// Les secousses : la caméra tremble en trois dimensions, selon la force du coup et sa distance. Elles s'ajoutent, retombent vite, et se règlent dans la pause.
const N=(t,a,b,c)=>(Math.sin(t*a+b)+.62*Math.sin(t*a*1.73+c)+.38*Math.sin(t*a*2.61+b*2.3))/2;
export function secousse(){let T=0,t=0,choc=0;return{
 /** f : force de 0 à 1. d : distance à la caméra. */
 ajouter(f,d=0){f*=Math.max(.0,1-Math.max(0,d-5)/20);if(f<=.01)return;T=Math.min(.95,Math.max(T,f)+Math.min(T,f)*.30);choc=Math.max(choc,f*f)},
 get force(){return T},
 appliquer(cam,dt,k){t+=dt;T=Math.max(0,T-dt*(1.15+1.5*T));choc*=Math.exp(-15*dt);if(!k||T<.02)return;const a=T*T*k,q=t*1;cam.rotateX(N(q,71,.3,1.7)*.021*a-choc*.016*k);cam.rotateY(N(q,63,2.1,.4)*.016*a);cam.rotateZ(N(q,49,4.2,2.9)*.026*a);cam.translateX(N(q,57,1.1,3.3)*.055*a);cam.translateY(N(q,67,3.7,.9)*.065*a)},
 raz(){T=choc=0}}}
