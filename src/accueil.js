// L'accueil : une boucle filmée par mode, un pan d'encre qui respire, et de l'air. Rien ici ne dépend du jeu : c'est à l'écran avant lui.
const $=i=>document.getElementById(i),al=(a,b)=>a+Math.random()*(b-a),PI=Math.PI;
const calme=matchMedia('(prefers-reduced-motion:reduce)');
/** Ce qui flotte dans chaque tableau : [couleurs, forme, vent x, vent y, combien, rotation]. */
const AIR={histoire:[['#e9f2f8','#aebfcc','#17202b','#ffc65a'],'eclat',14,-26,34,1.1],traverse:[['#ffffff','#2f56c8','#e9b23c','#b3222a'],'eclat',-9,-15,30,.8],arene:[['#e3202c','#c9202b','#ff5a4a','#f6e9ea'],'petale',-62,34,40,1.7],duel:[['#ffb03a','#ff6a24','#ffd98a','#d43a1a'],'braise',26,-74,62,.6]};
export function accueil({ouvert}){
 const A=$('accueil'),E=$('encre'),R=$('air'),e=E.getContext('2d'),r=R.getContext('2d'),V=Object.fromEntries([...A.querySelectorAll('.t')].map(t=>[t.dataset.t,t.querySelector('video')]));
 let W=0,H=0,D=1,bord=0,pied=0,nom='histoire',vu='',tb=0,te=0,ph=0,entree=-1,mx=0,my=0,sx=0,sy=0,der=0,P=[],coup=-1,lent=0,moyen=16;
 // ---- le pan : trois tracés du même geste, repassés l'un après l'autre
 const traits=[0,1,2].map(()=>Array.from({length:90},()=>[al(-1,1),Math.random(),al(-1,1)]));
 const taches=Array.from({length:26},()=>({k:Math.random(),d:al(.0,1)**2.2*150+6,r:al(.6,1)*(Math.random()<.2?8:2.6),a:al(.5,1.6)}));
 const taille=()=>{const c=getComputedStyle(A),b=innerWidth,h=innerHeight;D=Math.min(1.5,devicePixelRatio||1);W=b;H=h;for(const x of[E,R]){x.width=Math.round(b*D);x.height=Math.round(h*D)}const u=v=>{const s=c.getPropertyValue(v).trim();return parseFloat(s)*b/100};bord=u('--bord');pied=u('--pied');semer();encre()};
 const xa=y=>bord+(pied-bord)*y/H;
 function encre(){e.setTransform(D,0,0,D,0,0);e.clearRect(0,0,W,H);const T=traits[ph%3],n=T.length-1,k=entree<0?1:Math.min(1,entree/.42),q=1-(1-k)**3,fin=H*q*1.02,pt=(i,o=0,s=1)=>{const y=i/n*H;return[xa(y)+T[i][0]*3.2*s+(T[i][1]>.93?T[i][2]*13:0)+o,y]};
  e.save();if(k<1){e.beginPath();e.moveTo(0,0);e.lineTo(W,0);e.lineTo(W,fin-60);e.lineTo(0,fin+60);e.closePath();e.clip()}
  // l'encre
  e.fillStyle='#0b0d10';e.beginPath();e.moveTo(-4,-4);for(let i=0;i<=n;i++)e.lineTo(...pt(i));e.lineTo(-4,H+4);e.closePath();e.fill();
  // les poils du pinceau, qui débordent
  e.strokeStyle='#0b0d10';e.lineCap='round';for(let i=2;i<n;i+=3){const[x,y]=pt(i),l=26+T[i][1]*70,o=6+T[(i+7)%n][1]*20,dx=(pied-bord)/H;e.lineWidth=.8+T[i][1]*2.2;e.beginPath();e.moveTo(x+o,y);e.lineTo(x+o+dx*l+T[i][2]*2,y+l);e.stroke()}
  for(const t of taches){const y=t.k*H,x=xa(y)+t.d;e.fillStyle='#0b0d10';e.beginPath();e.ellipse(x+T[(t.k*n)|0][0],y,t.r*t.a,t.r/t.a,.8,0,7);e.fill()}
  // la coupure rouge
  e.fillStyle='#d3202c';e.beginPath();for(let i=0;i<=n;i++){const[x,y]=pt(i,-2,.9);i?e.lineTo(x,y):e.moveTo(x,y)}for(let i=n;i>=0;i--){const l=9+5*Math.sin(i*.09+1)+T[i][2]*2.2,[x,y]=pt(i,-1+l,.6);e.lineTo(x,y)}e.closePath();e.fill();
  e.strokeStyle='#0b0d10';for(let i=4;i<n-3;i+=6){if(T[i][1]<.45)continue;const[x,y]=pt(i,2+T[i][1]*7,.6),l=30+T[(i+3)%n][1]*80,dx=(pied-bord)/H;e.lineWidth=.7+T[i][1];e.beginPath();e.moveTo(x,y);e.lineTo(x+dx*l,y+l);e.stroke()}
  // un reflet court le long, de temps en temps
  if(coup>=0&&coup<.34){const y=H*(coup/.34*1.3-.15);const g=e.createLinearGradient(0,y-90,0,y+90);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(.5,'rgba(255,255,255,.95)');g.addColorStop(1,'rgba(255,255,255,0)');e.strokeStyle=g;e.lineWidth=5;e.beginPath();e.moveTo(xa(y-90)+9,y-90);e.lineTo(xa(y+90)+9,y+90);e.stroke()}
  e.restore()}
 // ---- l'air
 const grain=(p,neuf)=>{const c=AIR[nom];p.z=Math.random()**1.7;p.c=c[0][Math.random()*c[0].length|0];p.f=c[1];p.t=(p.f=='braise'?2+p.z*5:4+p.z*22)*Math.min(1.25,H/800);p.x=al(-.1,1.1)*W;p.y=neuf?al(-.1,1.1)*H:c[3]<0?H+40:-40;if(!neuf&&Math.abs(c[2])>50){p.y=al(-.2,.8)*H;p.x=c[2]<0?W+40:-40}p.a=al(0,7);p.b=al(-1,1)*c[5];p.o=al(0,7);p.v=al(.7,1.3);return p};
 const semer=()=>{P=Array.from({length:Math.round(AIR[nom][4]*(lent?.4:1))},()=>grain({},true)).sort((a,b)=>a.z-b.z)};
 const air=dt=>{const c=AIR[nom];r.setTransform(D,0,0,D,0,0);r.clearRect(0,0,W,H);for(const p of P){const k=.35+p.z*1.9;p.o+=dt*(1.1+p.z);p.a+=p.b*dt*1.6;p.x+=(c[2]+Math.sin(p.o)*18)*k*p.v*dt;p.y+=(c[3]+Math.cos(p.o*.7)*10)*k*p.v*dt;if(p.y<-60||p.y>H+60||p.x<-W*.2||p.x>W*1.2)grain(p);
   const x=p.x-sx*(8+60*p.z),y=p.y-sy*(5+36*p.z);r.save();r.translate(x,y);r.rotate(p.a);r.fillStyle=p.c;
   if(p.f=='braise'){const s=p.t*(.7+.3*Math.sin(p.o*6));r.globalAlpha=.9;r.beginPath();r.ellipse(0,0,s*1.9,s*.55,0,0,7);r.fill()}
   else if(p.f=='petale'){r.scale(1,.35+.65*Math.abs(Math.sin(p.o)));r.beginPath();r.moveTo(-p.t,0);r.quadraticCurveTo(-p.t*.2,-p.t*.62,p.t,-p.t*.12);r.quadraticCurveTo(-p.t*.1,p.t*.30,-p.t,0);r.fill()}
   else{r.scale(1,.25+.75*Math.abs(Math.sin(p.o)));r.beginPath();r.moveTo(-p.t*.6,-p.t*.4);r.lineTo(p.t*.5,-p.t*.7);r.lineTo(p.t*.75,p.t*.3);r.lineTo(-p.t*.2,p.t*.7);r.closePath();r.fill();if(p.t>9){r.strokeStyle='#0b0d10';r.lineWidth=1.4;r.stroke()}}
   r.restore()}};
 // ---- les tableaux
 const lire=n=>{for(const k in V){const v=V[k];if(k==n&&ouvert()&&!calme.matches){if(!v.src)v.src=v.dataset.src;v.play().catch(()=>{})}else v.pause()}};
 const poser=n=>{vu=n;for(const t of A.querySelectorAll('.t'))t.classList.toggle('on',t.dataset.t==n);lire(n);A.classList.remove('clos');semer()};
 const tableau=(n,net)=>{if(!n||n==nom&&vu)return;nom=n;if(net||calme.matches)return poser(n);A.classList.add('clos');clearTimeout(tb);tb=setTimeout(()=>poser(nom),130)};
 // les autres boucles se chargent quand la première tourne : le premier survol ne doit pas attendre
 V.histoire.addEventListener('canplaythrough',()=>{for(const k in V)if(!V[k].src){V[k].preload='auto';V[k].src=V[k].dataset.src}},{once:true});
 const boucle=t=>{requestAnimationFrame(boucle);const dt=Math.min(.05,(t-der)/1000);der=t;if(!ouvert()||document.hidden)return;if(calme.matches)return;
  sx+=(mx-sx)*(1-Math.exp(-5*dt));sy+=(my-sy)*(1-Math.exp(-5*dt));$('scene').style.transform=`scale(1.045) translate(${(-sx*1.1).toFixed(3)}%,${(-sy*.9).toFixed(3)}%)`;
  if(entree>=0&&(entree+=dt)>.6)entree=-1;if(coup>=0){if((coup+=dt)>.34)coup=-1}te+=dt;if(entree>=0||coup>=0||te>.125){if(te>.125){te=0;ph++;A.dataset.ph=ph%3}encre()}
  moyen+=(dt*1000-moyen)*.02;if(!lent&&moyen>30){lent=1;semer()}air(dt)};
 addEventListener('resize',()=>ouvert()&&taille());addEventListener('pointermove',v=>{mx=v.clientX/innerWidth*2-1;my=v.clientY/innerHeight*2-1});document.addEventListener('visibilitychange',()=>document.hidden?lire(''):ouvert()&&lire(nom));
 // toutes les six secondes, la lame repasse : le trait luit, le titre glisse
 setInterval(()=>{if(!ouvert()||calme.matches)return;coup=0;A.classList.remove('coupe');void A.offsetWidth;A.classList.add('coupe')},6200);
 const montrer=v=>{if(v){taille();entree=calme.matches?-1:0;A.classList.remove('entre');void A.offsetWidth;A.classList.add('entre');lire(nom)}else lire('')};
 taille();tableau('histoire',1);requestAnimationFrame(boucle);
 return{tableau,montrer,eclat(){coup=0}};
}
