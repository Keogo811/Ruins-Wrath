// L'enregistreur : il garde l'état du combat pendant qu'on joue, seulement autour des grands moments. À la demande il rejoue ces moments en trois
// dimensions, sous les caméras du réalisateur, et en fait un montage en mp4.
// Tout reste en mémoire. Rien n'est écrit ni envoyé : fermer la page efface tout, seul le téléchargement conserve le film.
import{journal,tampons}from'./sons.js';import{morceau}from'./musique.js';import{Bande,Rejeu}from'./bande.js';import{Realisateur,hasard}from'./realisateur.js';import{habiller}from'./habillage.js';import*as T3 from'three';
const IPS=30,GARDE=9,BUDGET=80,CIBLE=42;
// tempo mesuré de chaque thème, et l'instant où il devient fort : les coupes tombent sur le temps
const TEMPO={atash:[156,.312,69],'frater-ferrum':[138,.353,83],kolossos:[176,.277,99],'requiem-saxi':[72,.781,119],'sanguis-lapis':[76,.74,76],'shiroi-kaze':[168,.29,91]};
const MAX={parade:3,special:4,mur:2,exec:4,melee:4,serie:1,coup:2,terreur:1,entree:1,geant:2};
const octets=x=>!x?undefined:x instanceof ArrayBuffer?new Uint8Array(x.slice(0)):new Uint8Array(x.buffer,x.byteOffset,x.byteLength).slice();
const V3=(x=0,y=0,z=0)=>new T3.Vector3(x,y,z);
export class Enregistreur{
 constructor(m,fx,J,lire){this.m=m;this.fx=fx;this.J=J;this.lire=lire;this.pret=false;this.actif=true;this.bande=new Bande(m,fx.groupe);this.M=[];this.S=[];this.K=[];this.der=-1;this.titre=['',''];this.passe=null;this.id=0;journal.f=e=>{if(!this.pret||this.enCours)return;e.t=J.temps;this.S.push(e);if(this.S.length>6000)this.S.splice(0,1500);return e};
  // la force des coups, pour savoir où couper et où ralentir
  const tr=J.trembler,ch=J.choc;J.trembler=(f,...r)=>{this.pic(f);return tr.call(J,f,...r)};J.choc=(a,x)=>{this.pic(a*6);return ch.call(J,a,x)}}
 pic(f){if(!this.pret||f<.2)return;const t=this.J.temps,d=this.K.at(-1);if(d&&t-d.t<.05){d.f=Math.max(d.f,f);return}this.K.push({t,f});if(this.K.length>4000)this.K.splice(0,1000)}
 static get possible(){return typeof VideoEncoder!='undefined'&&typeof VideoFrame!='undefined'&&typeof OffscreenCanvas!='undefined'}
 /** Choisit la taille et le codeur : H.264 si le navigateur sait l'écrire, matériel d'abord. */
 async preparer(leger){if(!Enregistreur.possible)return false;const h=leger?720:1080,w=h*16/9;if(this.cfg&&this.H==h){this.pret=true;return true}
  const L=[];for(const c of['avc1.640028','avc1.4d0028','avc1.42e028','avc1.42001f','vp09.00.40.08','av01.0.08M.08'])for(const a of['prefer-hardware','no-preference'])L.push({codec:c,width:w,height:h,bitrate:h==1080?10e6:6e6,framerate:IPS,latencyMode:'quality',hardwareAcceleration:a,...(c.startsWith('avc')?{avc:{format:'avc'}}:{})});
  let ok=null;for(const c of L)try{if((await VideoEncoder.isConfigSupported(c)).supported){ok=c;break}}catch{}
  if(!ok)return false;this.cfg=ok;this.W=w;this.H=h;this.pret=true;return true}
 /** Le joueur ferme la fenêtre : on rend la main tout de suite. */
 annuler(){this.stop=true}
 arreter(){this.pret=false;this.bande.raz();this.M=[];this.S=[];this.K=[];this.passe=null}
 /** Une image du jeu, juste après le rendu. t : horloge du jeu. */
 image(t){if(!this.pret||!this.actif||this.enCours)return;if(t<this.der)this.der=t-1;if(t-this.der<1/IPS-.004)return;this.der=t;this.bande.prendre(t,this.lire());if(!(this.bande.st%30))this.ranger(t)}
 coder(t){const f=new VideoFrame(this.cv,{timestamp:Math.round(t*1e6),alpha:'discard'});this.enc.encode(f,{keyFrame:this.n++%60==0});f.close()}
 signer(bas=0){const g=this.g,k=this.H/1080;g.font=`800 ${30*k}px "Saira Condensed","Arial Narrow",sans-serif`;g.textAlign='right';g.textBaseline='alphabetic';g.fillStyle='rgba(255,255,255,.72)';g.fillText('RUINS WRATH',this.W-40*k,this.H-(bas?46:34)*k)}
 // ---------------------------------------------------------------- les moments
 /** Un instant fort autour de maintenant. */
 fort(type,s,avant=.6,apres=1){const t=this.J.temps;if(!this.pret)return;const d=this.M.at(-1);if(d&&d.type==type&&d.b>t-.3&&!d.ouvert){d.b=Math.max(d.b,t+apres);d.s=Math.max(d.s,s)+.4;return}this.M.push({type,s,a:t-avant,b:t+apres,id:++this.id})}
 ouvrir(type,s,avant=.4){if(!this.pret)return null;const m={type,s,a:this.J.temps-avant,b:1e9,ouvert:true,id:++this.id};this.M.push(m);return m}
 clore(m,apres=.3,max=6){if(!m||!m.ouvert)return;m.ouvert=false;m.b=Math.min(this.J.temps+apres,m.a+max)}
 /** Oublie ce qui n'appartient à aucun moment ; au-delà du budget, les plus faibles partent d'abord. */
 ranger(t){let tot=0;for(const m of this.M)tot+=Math.min(m.b,t)-m.a;while(tot>BUDGET){const L=this.M.filter(m=>!m.ouvert);if(!L.length)break;const f=L.reduce((a,b)=>b.s<a.s?b:a);tot-=f.b-f.a;this.M.splice(this.M.indexOf(f),1)}
  const M=this.M;this.bande.trier(c=>c.t>t-GARDE||M.some(m=>c.t>=m.a-.1&&c.t<=m.b+.4))}
 /** Un nouveau combat commence. Le précédent reste montable tant que celui-ci n'a rien donné. */
 nouveau(a,b){if(this.M.some(m=>m.s>=5)&&this.M.length>2)this.passe={M:this.M,bande:this.bande,S:this.S,K:this.K,titre:this.titre};this.bande=new Bande(this.m,this.fx.groupe);this.M=[];this.S=[];this.K=[];this.titre=[a,b];this.der=-1}
 get source(){const ok=x=>x&&x.M.filter(m=>m.s>=3).length>=2;return ok(this)&&(this.M.some(m=>m.s>=6)||!this.passe)?this:ok(this.passe)?this.passe:ok(this)?this:null}
 // ---------------------------------------------------------------- le montage
 choisir(o,varier=0){const t=this.J.temps,vu={},U=[];let tot=0;const L=o.M.map(m=>({...m,b:Math.min(m.b,t)})).filter(m=>m.b-m.a>.5).map(m=>({...m,v:m.s+(varier?(Math.random()-.5)*5:0)})).sort((a,b)=>b.v-a.v);
  for(const m of L){if((vu[m.type]||0)>=(MAX[m.type]??3)||m.s<4.2&&tot>14)continue;/* deux moments qui se touchent se partagent le temps ; le plus fort garde le sien */for(const q of U)if(m.a<q.b&&m.b>q.a){if(m.b>q.b)m.a=Math.max(m.a,q.b+.03);else if(m.a<q.a)m.b=Math.min(m.b,q.a-.03);else m.b=m.a}if(m.b-m.a<.9)continue;const d=Math.min(m.b-m.a,m.type=='entree'?3:5.8);if(tot+d>CIBLE+3)continue;U.push(m);tot+=d;vu[m.type]=(vu[m.type]||0)+1;if(tot>CIBLE)break}
  return U.sort((a,b)=>a.a-b.a)}
 /** Le film : on choisit les moments, on place les caméras, on rejoue image par image, on code, on sonorise. */
 async monter({varier=0,interface:ui=false,progres=()=>{},essai=null}={}){const o=this.source;if(!o||!this.cfg||this.enCours)throw new Error('rien');if(varier||!this.graine||this.go!==o){this.graine=(Math.random()*1e9)|0;this.go=o;this.sel=null}const al=hasard(this.graine);progres(.02);
  const nom=this.sel?.nom||morceau(),[bpm,ph,t0]=TEMPO[nom]||TEMPO['sanguis-lapis'],pas=60/bpm*(bpm>120?2:1),U=this.sel?.U||this.choisir(o,varier);this.sel={U,nom};const B=o.bande,F=B.F;
  // ---------------- chaque moment devient une suite d'images : l'instant rejoué pour chaque image du film
  const SC=[];let N=0;for(const m of U){let i=F.findIndex(f=>f.t>=m.a-.02);if(i<0)continue;let j=i;while(j+1<F.length&&F[j+1].t<=m.b+.02&&F[j+1].t-F[j].t<.4)j++;const a=F[i].t,L=F[j].t-a;if(L<.8)continue;
   // le coup le plus fort du moment se regarde au ralenti, sauf si le jeu l'a déjà ralenti
   let sl=null;if(m.s>=4.5){const k=o.K.filter(k=>k.t>a+.35&&k.t<a+L-.35).sort((x,y)=>y.f-x.f)[0];if(k&&k.f>.4){const z=F[B.F.findIndex(f=>f.t>=k.t)]||F[j];if(!z.len)sl=[k.t-.06,k.t+.24,.42]}}
   const plein=Math.min(m.type=='entree'?3:6.4,L+(sl?.3/.42-.3:0)),n=Math.max(1,Math.round(plein/pas)),dur=n*pas,k=Math.round((N/IPS+dur)*IPS)-N,Q=[];let t=a;for(let q=0;q<k&&t<=a+L+.03;q++){Q.push(Math.min(t,a+L));const v=sl&&t>=sl[0]&&t<sl[1]?sl[2]:1;t+=v/IPS}if(Q.length<20)continue;SC.push({m,Q,T:N/IPS,l:Q.length/IPS,n0:N});N+=Q.length}
  if(!SC.length)throw new Error('rien');
  // ---------------- les plans : coupes sur le temps, de préférence juste avant un coup
  const PL=[];for(const s of SC){const FF=s.Q.map(t=>{let a=0,z=F.length-1;while(a<z){const k=(a+z+1)>>1;if(F[k].t<=t+.004)a=k;else z=k-1}return F[a]});FF.ua=FF[0].ua;const R=new Realisateur(FF,(al()*1e9)|0,ui?.90:.70);if(this.R_){R.vus=this.R_.vus.slice(-3)}this.R_=R;const n=FF.length,bat=pas*IPS;let i=0,c=0;
   while(i<n-1){const L=[];for(const q of[1,2,3,4]){const e=Math.round((c+q)*bat);const l=e-i;if(l<IPS*.8||l>IPS*2.9||e>n+2)continue;const f=Math.min(n,e);let w=al()*.9+(l>IPS*1.1&&l<IPS*2.2?.5:0);if(f<n){const t=s.Q[f],k=o.K.filter(k=>k.t>t+.03&&k.t<t+.45).reduce((a,k)=>Math.max(a,k.f),0),ici=o.K.some(k=>Math.abs(k.t-t)<.05&&k.f>.35);w+=k*1.1-(ici?.8:0);if(n-f<IPS*.6)w-=3}L.push([w,f,q])}
    let e=n,q=1;if(L.length){L.sort((a,b)=>b[0]-a[0]);[,e,q]=L[0]}if(n-e<IPS*.45)e=n;const pr=FF.slice(i,e).filter(f=>f.pr).length/(e-i);let p;if(pr>.85&&al()<.30&&this.dO!==1){p={orig:1,P:{n:'jeu'}};this.dO=1}else{p=R.choisir(i,e-1,1/IPS,FF[i].mo,{premier:!i,fort:s.m.s>=7});this.dO=0}PL.push({s,i,e,p,FF});i=e;c+=q}}
  // ---------------- le rejeu
  this.enCours=true;this.stop=false;const m=this.m,cam=m.cam,J=this.J,taille=[m.r.getPixelRatio(),m.r.domElement.clientWidth,m.r.domElement.clientHeight];let rj=null,er=null;this.sortie=[];this.meta=null;this.n=0;this.cv=new OffscreenCanvas(this.W,this.H);this.g=this.cv.getContext('2d',{alpha:false});
  this.enc=new VideoEncoder({output:(c,x)=>{if(x?.decoderConfig)this.meta=this.meta||{decoderConfig:{...x.decoderConfig,description:octets(x.decoderConfig.description)}};const d=new Uint8Array(c.byteLength);c.copyTo(d);this.sortie.push({t:c.timestamp/1e6,k:c.type=='key',d})},error:e=>er=e});this.enc.configure(this.cfg);
  const FIN=2.6,Tf=N/IPS,T=Tf+FIN,souffler=async()=>{while(this.enc.encodeQueueSize>6&&!er)await new Promise(r=>setTimeout(r,2));if(er)throw er};
  try{rj=new Rejeu(B,m);m.taille(this.W,this.H,1);let net=null,fait=0,enc=-9,tt=performance.now(),foy=4;const c=V3(),r=V3(),d=V3();
   for(const{s,i,e,p,FF}of PL){const mo=FF[i].mo;for(let q=i;q<e;q++){if(this.stop)throw new Error('annulé');const t=s.Q[q],f=FF[q],u=e-i>1?(q-i)/(e-1-i):0,T_=(s.n0+q)/IPS;if(essai&&(q-i)%essai.pas!=essai.pas>>2)continue;
     if(p.orig){const g=F[Math.min(F.length-1,F.indexOf(f)+1)],w=g.t-f.t>0&&g.t-f.t<.12?Math.min(1,Math.max(0,(t-f.t)/(g.t-f.t))):0;cam.position.fromArray(f.cp);cam.quaternion.fromArray(f.cq);if(w&&c.fromArray(g.cp).distanceTo(cam.position)<1.2){cam.position.lerp(c,w);cam.quaternion.slerp(new T3.Quaternion().fromArray(g.cq),w)}cam.fov=f.fov;r.set(f.a[0],f.a[1]+1.1,f.a[2])}
     else{const k=q-i;c.copy(p.C[k]);r.copy(p.R[k]);c.x+=Math.sin(T_*1.9)*.010;c.y+=Math.sin(T_*2.7+1)*.010;cam.position.copy(c);cam.up.set(0,1,0);cam.lookAt(r);if(p.ro)cam.rotateZ(p.ro);cam.fov=p.f[0]+(p.f[1]-p.f[0])*u}
     // la caméra encaisse les coups
     if(!p.orig){let a=0;for(const k of o.K)if(k.t<=t&&k.t>t-.5)a+=Math.min(1,k.f)*Math.exp(-(t-k.t)*8);a=Math.min(1,a)*.55;if(a>.01){cam.rotateX(Math.sin(T_*71)*.011*a);cam.rotateY(Math.sin(T_*63+2)*.010*a);cam.rotateZ(Math.sin(T_*49+4)*.014*a)}}
     cam.updateProjectionMatrix();cam.updateMatrixWorld(true);rj.poser(t);if(net!==p){net=p;p.orig||rj.degager(p.C,[p.S.A,p.P.qui==1?null:p.S.B])}const W=m.U;W.rouge.value=W.vite.value=W.froid.value=0;W.shk.value.multiplyScalar(.5);if(W.encre.value>.5){if(T_-enc>.075&&T_-enc<2.2)W.encre.value=0;else if(T_-enc>=2.2)enc=T_}
     if(W.aur.value.z>.003){const b=f.e.find(x=>x[0]===f.b);if(b){d.set(b[1],b[2]+1.5*b[4],b[3]).project(cam);if(d.z<1)W.aur.value.set((d.x+1)/2,(d.y+1)/2,W.aur.value.z*.8);else W.aur.value.z*=.4}}
     {const B_=f.e.find(x=>x[0]===f.b),h=p.orig?B_&&d.set(B_[1],B_[2]+1.2,B_[3]).distanceTo(cam.position)<r.distanceTo(cam.position)?B_:null:p.P.qui==2?B_:null,z=h?d.set(h[1],h[2]+1.2,h[3]).distanceTo(cam.position):r.distanceTo(cam.position);foy=q==i?z:foy+(z-foy)*.25}
     const debut=T_<.35?1-T_/.35:0;m.fini={foyer:foy,ouverture:p.P.pres?1:p.orig?.4:.75,bandes:ui?0:1-(16/9)/2.39,noir:debut};m.rendre(d.set(...f.a),rj.g2);this.g.drawImage(m.r.domElement,0,0,this.W,this.H);if(ui&&!debut)habiller(this.g,f,this.W,this.H);else if(!ui)this.signer(1);if(ui)this.signer();if(essai){essai.f(this.cv,`${T_.toFixed(1)} ${s.m.type} ${p.P.n} ${p.note?.toFixed(1)??''}`);await new Promise(r=>setTimeout(r,0));continue}this.coder(T_);fait++;
     await souffler();if(performance.now()-tt>60){progres(.04+.78*fait/N);await new Promise(r=>setTimeout(r,0));tt=performance.now()}}}
   m.fini=null;if(essai)return{plans:PL.map(p=>p.s.m.type+':'+p.p.P.n)};const n=Math.round(FIN*IPS);for(let i=0;i<n;i++){this.finir(i/IPS,o.titre);this.coder(Tf+i/IPS);await souffler()}await this.enc.flush();if(er)throw er}
  finally{m.fini=null;rj?.finir();m.taille(taille[1],taille[2],taille[0]);this.enc=null;this.enCours=false;m.rendre(V3(...F.at(-1).a),this.fx.groupe)}
  progres(.84);const F_=this.sortie;this.sortie=[];const son=await this.sonoriser(o,SC,Tf,T,nom,ph,t0,pas);progres(.93);
  const{Muxer,ArrayBufferTarget}=await import('./lib/mp4-muxer.js');let ac=null;if(son&&typeof AudioEncoder!='undefined')for(const c of[{codec:'mp4a.40.2',n:'aac'},{codec:'opus',n:'opus'}])try{const g={codec:c.codec,sampleRate:48000,numberOfChannels:2,bitrate:192000};if((await AudioEncoder.isConfigSupported(g)).supported){ac={g,n:c.n};break}}catch{}
  const cod=this.cfg.codec.startsWith('avc')?'avc':this.cfg.codec.startsWith('vp09')?'vp9':'av1',mx=new Muxer({target:new ArrayBufferTarget(),video:{codec:cod,width:this.W,height:this.H,frameRate:IPS},...(ac?{audio:{codec:ac.n,numberOfChannels:2,sampleRate:48000}}:{}),fastStart:'in-memory'});
  F_.forEach((c,i)=>{const s=F_[i+1]?.t??T;mx.addVideoChunkRaw(c.d,c.k?'key':'delta',Math.round(c.t*1e6),Math.max(1,Math.round((s-c.t)*1e6)),this.meta)});
  if(ac){let er=null;const e=new AudioEncoder({output:(c,m)=>mx.addAudioChunk(c,m),error:x=>er=x});e.configure(ac.g);const n=son.length,L=son.getChannelData(0),R=son.getChannelData(1),B=4800;for(let i=0;i<n;i+=B){const k=Math.min(B,n-i),d=new Float32Array(k*2);d.set(L.subarray(i,i+k),0);d.set(R.subarray(i,i+k),k);const a=new AudioData({format:'f32-planar',sampleRate:48000,numberOfFrames:k,numberOfChannels:2,timestamp:Math.round(i/48000*1e6),data:d});e.encode(a);a.close();if(e.encodeQueueSize>30)await new Promise(r=>setTimeout(r,2))}await e.flush();e.close();if(er)throw er}
  mx.finalize();progres(1);const blob=new Blob([mx.target.buffer],{type:'video/mp4'});return{blob,duree:T,plans:PL.map(p=>p.s.m.type+' : '+p.p.P.n+(p.p.note!==undefined?' '+p.p.note.toFixed(1):'')),w:this.W,h:this.H,codec:cod,son:ac?.n||null,titre:o.titre}}
 /** La dernière image : le titre, sur un noir qui s'ouvre. */
 finir(t,[a,b]){const g=this.g,W=this.W,H=this.H,k=H/1080,io=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};g.fillStyle='#07090c';g.fillRect(0,0,W,H);const s=1.22-.22*io(t/.16)+.012*t;g.save();g.translate(W/2,H*.46);g.scale(s,s);g.textAlign='center';g.textBaseline='middle';g.font=`800 ${250*k}px "Saira Condensed","Arial Narrow",sans-serif`;g.fillStyle='#d3131f';g.globalAlpha=io(t/.10);g.fillText('RUINS WRATH',0,0,W*.92);g.restore();if(a){g.textAlign='center';g.textBaseline='middle';g.globalAlpha=io((t-.35)/.3);g.fillStyle='#f1eee6';g.font=`600 ${50*k}px "Saira Condensed","Arial Narrow",sans-serif`;g.fillText(b?`${a} contre ${b}`:a,W/2,H*.66)}g.globalAlpha=1;const f=io((t-2.2)/.4);if(f>0){g.fillStyle=`rgba(0,0,0,${f})`;g.fillRect(0,0,W,H)}}
 /** Rejoue hors ligne les sons entendus pendant chaque plan, sous une seule musique. */
 async sonoriser(o,SC,Tf,T,nom,ph,t0,pas){const B=await tampons();const c=new OfflineAudioContext(2,Math.ceil(T*48000),48000),z=c.createDynamicsCompressor(),zg=c.createGain(),bs=c.createGain(),bm=c.createGain();z.threshold.value=-8;z.ratio.value=8;z.attack.value=.004;z.release.value=.16;zg.gain.value=.74;z.connect(zg).connect(c.destination);bs.gain.value=.85;bs.connect(z);bm.connect(z);
  if(B)for(const s of SC)for(const e of o.S){if(e.t<s.Q[0]-.02||e.t>s.Q.at(-1)-.02)continue;let z=s.Q.findIndex(t=>t>=e.t);if(z<0)z=0;const q=z/IPS;const b=B[e.b];if(!b)continue;const n=c.createBufferSource(),g=c.createGain();n.buffer=b;n.playbackRate.value=e.h;const t=s.T+Math.max(0,q);g.gain.setValueAtTime(e.v,t);/* rien ne déborde sur le plan suivant, sauf une courte traîne */const fin=Math.min(t+e.d/e.h,s.T+s.l+.25);if(t+e.d/e.h>fin){g.gain.setValueAtTime(e.v,Math.max(t,fin-.22));g.gain.linearRampToValueAtTime(0,fin)}n.connect(g).connect(bs);n.start(t,e.o,e.d);n.stop(fin+.02)}
  try{const r=await fetch(new URL(`../musiques/${nom}.mp3`,import.meta.url));if(!r.ok)throw r.status;const b=await new OfflineAudioContext(2,1,48000).decodeAudioData(await r.arrayBuffer()),n=c.createBufferSource();n.buffer=b;n.loop=true;const debut=ph+Math.round((Math.max(0,Math.min(t0-Tf*.62,b.duration-T-1))-ph)/pas)*pas;bm.gain.setValueAtTime(0,0);bm.gain.linearRampToValueAtTime(.62,.25);bm.gain.setValueAtTime(.62,Math.max(.3,T-1.3));bm.gain.linearRampToValueAtTime(0,T-.05);n.connect(bm);n.start(0,Math.max(0,debut))}catch(e){console.warn('Montage sans musique',e)}
  return c.startRendering()}
}
