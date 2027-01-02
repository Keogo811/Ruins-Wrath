// Clavier et souris. Les touches sont repérées par leur place : ZQSD en AZERTY, WASD en QWERTY.
const DIR={KeyW:[0,1],ArrowUp:[0,1],KeyS:[0,-1],ArrowDown:[0,-1],KeyA:[-1,0],ArrowLeft:[-1,0],KeyD:[1,0],ArrowRight:[1,0]};
const TOL=.085,DOUBLE=.27; // tolérance pour les deux clics, délai de la double touche
export function entrees(cv){
 const e={bas:new Set,dx:0,dy:0,tir:false,verrou:false,actif:false,file:[],t:0};let g=null,d=null,dg=-9,dt_=-9,der='',lx=null,ly=null;
 const pousse=(q,o)=>e.file.push({q,t:e.t,...o});
 addEventListener('keydown',v=>{if(!e.actif)return;if(DIR[v.code]||v.code=='Space')v.preventDefault();if(v.repeat)return;e.bas.add(v.code);if(DIR[v.code]){if(der==v.code&&e.t-dt_<DOUBLE){pousse('esquive',{dir:DIR[v.code]});dt_=-9}else dt_=e.t;der=v.code}if(v.code=='Space')pousse('saut');if(v.code=='KeyR')pousse('recharge');if(v.code=='KeyE')pousse('relais')});
 addEventListener('keyup',v=>e.bas.delete(v.code));addEventListener('blur',()=>{e.bas.clear();e.tir=false;g=d=null});
 addEventListener('contextmenu',v=>{if(e.actif||v.target==cv)v.preventDefault()});
 addEventListener('mousedown',v=>{if(!e.actif)return;if(v.button==0){g=e.t;if(d&&!d.s&&e.t-d.t<.20){d={t:d.t,f:1,s:1};g=null;e.tir=false;pousse('special')}}if(v.button==2){if(g!==null&&e.t-g<TOL){g=null;d={t:e.t,f:1,s:1};pousse('special')}else if(e.tir){e.tir=false;g=null;d={t:e.t,f:1,s:1};pousse('special')}else d={t:e.t}}});
 addEventListener('mouseup',v=>{if(v.button==0){if(g!==null&&!e.tir&&e.actif)pousse('balle');g=null;e.tir=false}if(v.button==2){if(d&&!d.f&&e.actif)pousse('coup');d=null}});
 addEventListener('mousemove',v=>{if(!e.actif)return;if(e.verrou){e.dx+=v.movementX;e.dy+=v.movementY}else{if(lx!==null){e.dx+=(v.clientX-lx)*1.6;e.dy+=(v.clientY-ly)*1.6}lx=v.clientX;ly=v.clientY;e.bord=lx<cv.clientWidth*.06?-1:lx>cv.clientWidth*.94?1:0}});
 document.addEventListener('pointerlockchange',()=>{e.verrou=document.pointerLockElement==cv;if(!e.verrou&&e.actif&&e.eu){e.actif=false;e.pause?.()}e.eu=e.verrou});
 e.verrouiller=async()=>{try{await cv.requestPointerLock({unadjustedMovement:false})}catch{try{await cv.requestPointerLock()}catch{}}};
 e.maj=dt=>{e.t+=dt;if(g!==null&&e.t-g>=TOL)e.tir=true;if(d&&!d.f&&e.t-d.t>=TOL){d.f=1;pousse('coup');d.f=1}e.maintien=!!d;if(e.bord&&!e.verrou)e.dx+=e.bord*900*dt};
 e.direction=()=>{let x=0,z=0;for(const k of e.bas)if(DIR[k]){x+=DIR[k][0];z+=DIR[k][1]}x=Math.sign(x);z=Math.sign(z);const l=Math.hypot(x,z)||1;return[x/l,z/l,x||z]};
 e.vider=()=>{const f=e.file;e.file=[];return f};return e}
