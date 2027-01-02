// Chapitre I, « La chute » : l'ouverture jouable. Une règle à la fois : la situation la réclame, une consigne courte la nomme,
// le temps s'arrête la première fois, ralentit la deuxième, puis plus rien n'aide. Deux échecs de suite, et l'aide revient.
import * as T from 'three';import{ville,Z}from'./ville.js';import{soeur,mouler,oiseaux,traversee}from'./spectres.js';import{Acteur,angle}from'./acteur.js';import{direct}from'./corps.js';import{GARDES,ENNEMI,M,O,garde}from'./mouvements.js';import{mix,lisse,enLair,plongeon}from'./poses.js';import{son,parler,bruit,ambiance,silence,chargerRecit}from'./sons.js';import{jouer,intensite,preparerLycoris}from'./musique.js';import{lycoris}from'./lycoris.js';import{ARTS}from'./arts.js';import{peuple}from'./vie.js';import{plateau}from'./plateau.js';import{matin}from'./matin.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),PI=Math.PI;
/** L'oeil : bas sur l'horizon de la ville, puis levé au-dessus de la cathédrale. */
const BAS=new T.Vector3(.10,.43,.88).normalize(),HAUT=new T.Vector3(.03,.74,.67).normalize();
const st=o=>direct({...structuredClone(GARDES.statue),...o});
/** Attitudes de la foule au moment où le ciel s'est brisé. */
const POSES=()=>({ciel:st({t:[-14,6,0],h:[-46,0,4],ml:[.16,-.74,.10],mr:[.14,-.76,.06]}),montre:st({t:[-10,-10,0],h:[-40,-8,0],mr:[.20,.62,.62],ml:[.16,-.72,.12]}),abri:st({c:[0,-.14,-.03],b:[-4,16,0],t:[14,20,6],h:[26,10,0],mr:[.06,.50,.26],ml:[.04,.44,.34]}),fuit:direct(M.courseC(O.courseC.T*.22)),prie:direct(ENNEMI.genou(1)),tete:st({c:[0,-.22,0],t:[24,0,0],h:[22,0,0],ml:[.05,.46,.12],mr:[.05,.46,.12]})});
let foule=[];
/** Les consignes : touches, ce qu'il faut faire, pourquoi. */
const CONSIGNES={marche:[['zqsd'],'Avance','La souris tourne la tête'],frappe:[['cd'],'Frappe'],fonce:[['Z','Z'],'Fonce','Deux fois, vite : tu charges et tu frappes'],court:[['Z','+','maj'],'Cours','La pierre te rattrape'],tire:[['cg'],'Tire','Trop haut pour ta lame'],
 pare:[['cd'],'Pare','Un seul clic, dès que le cercle devient jaune'],esquive:[['Q','Q','ou','D','D'],'Esquive','Dès que le cercle devient jaune'],contre:[['cd'],'Contre','Une esquive parfaite ralentit le temps'],rouge:[['Q','Q','ou','D','D'],'Rouge : ne pare pas, esquive','Aucune lame n’arrête ce coup-là'],renvoie:[['cd'],'Renvoie la balle','Un seul clic, quand le cercle devient jaune'],reflexe:[['cd','ou','Q','Q'],'Pare ou esquive','Dès que le cercle devient jaune'],
 dirige:[['zqsd','+','cd'],'Dirige tes coups','Tiens la direction d’un ennemi et frappe : tu passes de l’un à l’autre'],enchaine:[['Q','Q','puis','cd'],'Esquive, frappe, recommence','Plus tu alternes, plus tu frappes fort'],poursuis:[['Z','Z'],'Ne les lâche pas','Dès qu’un tombe, fonce sur le suivant'],
 genou:[['cd'],'Mets-le à genoux','Frappe sans t’arrêter'],acheve:[['deux'],'Achève-le','Tu reprends de la vie'],special:[['deux'],'Attaque spéciale','Un cran de fureur est plein'],peur:[['deux'],'Enchaîne les exécutions','Ils prennent peur et s’enfuient'],
 saute:[['Z','+','espace'],'Saute','Une deuxième fois en l’air, pour aller plus loin'],mur:[['Z','+','espace'],'Saute contre le mur','Garde Z appuyé : tu cours dessus'],rebond:[['espace'],'Rebondis','Sur le mur d’en face'],grimpe:[['Z','+','maj'],'Cours droit dans le mur','Tu le grimpes tout seul'],
 geant:[['Z','+','espace'],'Saute sur lui','Au sol, sa pierre encaisse. Sa nuque, non'],nuque:[['cd'],'Frappe sa nuque','Autant de fois que tu peux'],secoue:[['espace'],'Saute !','Il se secoue'],finir:[['deux'],'Achève le géant']};
export async function chapitre({J,s,cam,m,fx,part,EN,TROUPE,naitre,ui,entrees:e,st:stat,cloner,jeuMat,charger}){
 const U=m.U,mo=ville(s,fx,m.caches,U),[fa]=await Promise.all([soeur(fx.groupe,U,charger,cloner),chargerRecit(),preparerLycoris()]),fl=lycoris(fx.groupe,U),oi=oiseaux(fx.groupe,U),tv=traversee(fx.groupe,U),PO=POSES();
 // ---- les habitants : bien vivants tant que la pierre ne les a pas rejoints, puis figés dans leur geste
 const reste=(x,z)=>Math.min(z-U.front.value,Math.hypot(x,z)-U.cratere.value),gens=await peuple(J,s,{reste,sol:(x,z,y)=>mo.sol(x,z,y),pousser:(p,r)=>mo.pousser(p,r)},J.foule);gens.montrer(false);
 const LIEUX={ciel:[[-3.2,20],[3.4,34],[-6,75],[5,92],[11,86],[-10.4,101]],montre:[[3.3,21.5],[-3.4,42],[8.4,74],[-11,91]],abri:[[2.9,27.6],[-3.5,34.6],[14.8,93],[-5.4,103]],fuit:[[-2.6,28.5,.2],[2.9,42.4,-.2],[10.4,101,.4],[-15.8,84,-.5]],prie:[[3.5,48.6],[-8.4,85],[7.2,206],[-8,209]],tete:[[-3.4,49.5],[15.6,76],[-9,199],[13.5,222]]},GESTES={ciel:['ciel','ciel2'],montre:['ciel2','crie'],abri:['recule','crie'],fuit:['f2'],prie:['terre'],tete:['terre','recule']};
 const peupler=()=>{const D=[];for(const k in LIEUX)for(const[x,z,c]of LIEUX[k])D.push({x,z,cap:c??al(-.5,.5),cyc:GESTES[k],k:D.length%6,vite:k=='fuit'?9:al(.8,2.2)});gens.poser(D);foule=gens.liste.map(p=>({x:p.pos.x,z:p.pos.z}));gens.neuf=1;gens.montrer(true)};
 function pose(k){return PO[k]}
 const R={mo,fl,c:null,att:null,rates:0,dist:0,morts:{},lecEsq:0,aide:false,actif:false,peur:false,cine:null,i:0,t:0,te:0,su:{},lecon:0,figes:[],tempoV:1,ombre:0};
 const H=()=>J.heros,D2=(a,x,z)=>Math.hypot(a.x-x,a.z-z);
 // ---------------------------------------------------------------- outils de mise en scène
 const vider=()=>{for(const q of EN){q.lache();q.vivant=false;q.fige=null;q.peur=0;q.g.visible=false;q.scene=null;q.arr=0;q.lecon=false}J.proj.vider();R.figes=[];R.att=null;R.lecEsq=0};
 const fige=(c,x,z,p,cap=0)=>{const q=naitre(c,x,z,false);if(!q)return null;q.figer(p,cap);R.figes.push(q);return q};
 const lever=(n,t=.9)=>{const h=H().pos;const L=R.figes.filter(q=>q.fige).sort((a,b)=>a.pos.distanceTo(h)-b.pos.distanceTo(h)).slice(0,n);for(const q of L){q.eveiller(J,t+al(0,.35));}R.figes=R.figes.filter(q=>q.fige);return L};
 const ombre=(x,z,y,n)=>{const q=naitre('o',x,z,false);if(q&&n)q.percher({p:V(x,0,z),n,h:9},y);return q};
 const vifs=()=>EN.filter(q=>q.vivant).length;
 const plus=(f,d)=>{R.apres.push({f,t:d})};
 const va=(p,v=1)=>{R.vers={p:p.clone(),t:v}};
 const placer=(x,z,cap=0,y=0)=>{const h=H();h.raz();h.pos.set(x,y,z);h.cap=cap;J.camCap=cap;J.pente=-.10;R.sur=h.pos.clone();R.jeu.recadrer(h.pos,cap)};
 const vie=(q)=>{const L=document.getElementById('hud').classList;for(const c of['v','m','f','p'])L.toggle('sans-'+c,!q.includes(c))};
 const montrer=c=>document.getElementById('hud').classList.remove('sans-'+c);
 const fantome=(p,x,y,z,vers)=>{if(fa.la&&fa.o.position.distanceTo(V(x,y,z))<.3)return;fa.montrer(p,V(x,y,z),vers??H().pos);bruit('fantome',{v:.8})},partir=()=>{if(fa.la){fa.cacher();bruit('fantome',{v:.45,h:1.25})}};
 const geste=(q,p,o)=>{R.g=[q,p,o]};
 /** Affiche une consigne tant qu'on la redemande. n sur m : les réussites déjà faites. p : priorité. */
 const dire=(id,{n=0,m=0,p=1}={})=>{if(!R.c||p>R.c.p)R.c={id,n,m,p}},bravo=()=>{ui.bravo();son('parfait',{v:.35,h:1.3})},su=(k,n=1)=>(R.su[k]||0)>=n;
 const niveau=()=>(R.morts[E[R.i].nom]||0)>1?R.facile:R.dif;
 const front=(z,v)=>{R.fz=z;R.fv=v},cratere=(r,v)=>{R.cr=r;R.cv=v};
 // ================================================================ le chemin, étape par étape
 const E=[
 {nom:'chute',debut(){vider();vie('');jouer('lycoris');intensite(0);U.vie.value=1;U.casse.value=0;U.front.value=-99;U.cratere.value=0;front(-99,99);cratere(0,99);R.peur=false;R.lecon=0;R.ombre=0;R.su={};placer(0,0);H().fureur=0;oi.centre(0,40);ouverture()},maj(){}},
 // ---- le premier geste : frapper. L'ombre est sur toi, le temps attend
 {nom:'reveil',depart:[0,0],debut(){vider();vie('');placer(0,0);H().fureur=0;U.casse.value=.42;U.vie.value=1;U.cratere.value=3;U.front.value=-99;front(-99,99);cratere(3,99);ambiance('oiseaux',.0);ambiance('vent',.35);reveil()},maj(){}},
 {nom:'cour',depart:[0,0],debut(re){if(re){vider();vie('v');placer(0,0);U.casse.value=.42;U.cratere.value=7;front(-99,99)}cratere(9,1.1);ambiance('vent',.5);ambiance('oeil',.25);intensite(0);this.a=0;R.dist=0},maj(dt){const h=H(),z=h.pos.z;
   if(R.te>.3&&!this.a&&h.etat!='exec'){this.a=1;fantome('debout',0,0,14.7);fl.chemin([[0,0,z+1.2,0,0,17]],{avance:18})}
   if(this.a==1&&!su('marche'))dire('marche');if(this.a==1&&R.dist>2.6){this.a=2;R.su.marche=1;bravo();const q=ombre(0,z+6);if(q){q.t1=.15;q.pv=q.pv0=30}montrer('v');intensite(1)}
   if(this.a==2){const q=EN.find(q=>q.vivant&&!q.absente);if(q){dire('frappe');if(D2(h.pos,q.pos.x,q.pos.z)<4)geste('cd',q.centre())}if(!vifs()){this.a=3;this.tb=.45;bravo()}}
   // foncer : la statue attend, hors de portée ; seul l'élan la brise
   if(this.a==3&&(this.tb-=dt)<0){this.a=4;partir();const q=this.q=naitre('s',0,Math.min(13.2,Math.max(8,z+7.4)),false);if(q){q.dt0=.5;q.pv=6;q.lecon='fonce'}}
   if(this.a==4){const q=this.q;if(q?.vivant){if(q.lecon&&q.naissance>q.dt0&&!q.scene){q.etat='sonne';q.sonne=1}dire('fonce');if(q.lecon&&q.naissance>q.dt0)geste('zz',q.os('spine01'))}else{this.a=5;intensite(0)}}
   if(this.a==5&&z>15.5)aller('rue')}},
 // ---- courir, puis tirer : la pierre avance plus vite qu'un marcheur, et elle mord
 {nom:'rue',depart:[0,17],debut(re){vider();montrer('v');if(re)placer(0,17);cratere(9,99);U.front.value=re?5:Math.max(U.front.value,3);front(U.front.value,9);ambiance('petrifie',.55);bruit('panique',{v:.5});if(!re)for(let i=0;i<7;i++){const p=gens.ajouter({k:i%6,x:al(-2.4,2.4),z:19+i*2.3,cap:0});p.etat='fuit';p.tv=.1*i;p.af=al(-.12,.12);p.vf=al(3.0,4.3);p.court=1}jouer('lycoris');intensite(1);this.a=0;this.c=0;fantome('marche',0,0,36,V(0,0,60));
   fl.chemin([[0,0,16.5,2.5,0,22.6],[2.5,0,22.6,2.5,0,25.6],[2.5,0,25.6,-2,0,29.8],[-2,0,29.8,-2,0,32.6],[-2,0,32.6,0,0,37.4],[-.8,1.2,38.5,.8,1.2,38.5],[0,0,39.6,0,0,50]],{avance:17});this.L=[ombre(4.5,48.6,3.3,V(-1,0,0)),ombre(-4.5,50.4,3.7,V(1,0,0))].filter(Boolean);for(const q of this.L)q.pv=q.pv0=13},
  maj(dt){const h=H(),z=h.pos.z,f=U.front.value,e=z-f;
   if(this.a<2){front(36,R.te<1?0:e>15?10:4.5);this.c=h.vloc>5?this.c+dt:this.c;if(z<40&&(this.c<1.2||e<5.5||h.vloc<4))dire('court');if(this.c>=1.2&&!R.su.court){R.su.court=1;bravo()}
    // rattrapé : la pierre lui prend de la vie, jamais tout
    if(e<1.2&&z<37.5&&R.te>1){h.pv=Math.max(14,h.pv-11*dt);U.rouge.value=Math.max(U.rouge.value,.55);if((this.td=(this.td||0)-dt)<0){this.td=.7;son('brise',{v:.35,h:1.4});J.secouer(.006)}}}
   if(this.a==0&&z>29){this.a=1;partir()}if(this.a<2&&z>40.4){this.a=2;va(this.L[0]?.pts?.[2]||V(3,3.3,48),.9);son('surprise',{v:.8});montrer('m')}
   const v=this.L.filter(q=>q.vivant),p=v[0];if(this.a==2&&p){dire('tire',{n:2-v.length,m:2});geste('cg',p.pts[2].clone())}
   for(const q of v)if(q.mo=='mur'&&(q.pv<q.pv0||z>47||this.a==2&&(this.tt=(this.tt||0)+dt)>18))q.t1=Math.min(q.t1,.12);
   if(this.a==2&&!v.length){this.a=3;bravo()}if(this.a==3&&z>50.5)aller('passage')}},
 // ---- le duel : parer deux fois, esquiver et contrer deux fois. Un seul adversaire à la fois, aucune autre issue
 {nom:'passage',depart:[0,51.5],debut(re){vider();if(re)placer(0,51.5);montrer('v');U.front.value=Math.max(U.front.value,30);front(44,8);ambiance('petrifie',.3);mo.portes[0].fermer();jouer('lycoris');intensite(0);this.k=0;this.tb=0;this.a=0;R.lecon=0;fantome('debout',0,0,69.4);fl.chemin([[0,0,51,0,0,57]]);
   this.G=[fige('s',0,60,pose('ciel'),0),fige('s',1.5,62.2,pose('tete'),.2),fige('s',-1.5,63.8,pose('ciel'),-.2),fige('s',.7,65.3,pose('montre'),.1),fige('s',-.4,68.2,pose('ciel'),0)]},
  maj(dt){const h=H(),z=h.pos.z,k=this.k,q=this.G[k],id=k<2?'pare':k<4?'esquive':'rouge',pg=k<4?{n:k%2,m:2}:{n:0,m:1};front(Math.max(R.fz,z-8),4);
   if(k<5&&q){if(q.fige){if(k?(this.tb-=dt)<0:D2(h.pos,0,60)<6.8){partir();q.eveiller(J,k?.75:1.2);q.lecon=id;q.att=.1;R.lecon=k%2?1:2;R.lecEsq=k<2?0:R.lecon;intensite(1);R.prog=pg}}
     else if(q.vivant){if(!(h.contre>0))dire(id,pg);if(q.etat=='marche'&&q.att>.3)q.att=.2;if(q.lecon=='contre'&&!(h.contre>0)&&!q.scene&&h.etat!='exec'){q.lecon=id;R.lecEsq=R.lecon=2}else if(q.lecon&&!R.lecon)R.lecon=1}
     else{this.k++;this.tb=.35;R.lecon=0;R.lecEsq=0}}
   if(this.k==5&&!this.a){this.a=1;bravo();intensite(0);plus(()=>{mo.portes[0].ouvrir();bruit('grille');J.secouer(.012);fantome('debout',0,0,81.5);fl.chemin([[0,0,z>60?z+1:60,0,0,75]])},.6)}if(this.a==1&&z>71.5)aller('souvenir')}},
 // ---- le souvenir : ce qu'il sait faire. Le film d'un combat maîtrisé, avant d'en livrer un
 {nom:'souvenir',depart:[0,73],debut(){vider();placer(0,73);jouer(null);fl.fin();bruit('fantome');ui.eclair();let fini=()=>true;scene([{d:1e9,debut(){fini=ui.film(true)},f(t){vue(V(0,2,70),V(0,2,90));if(fini())R.cine.suite=true},fin(){ui.film(false);ui.eclair()}}],()=>aller('place'),{passable:true})},maj(){}},
 // ---- la place : achever pour vivre, dépenser sa fureur, puis faire peur
 {nom:'place',depart:[0,73],debut(re){vider();montrer('v');montrer('m');if(re){placer(0,73);montrer('f')}U.front.value=Math.max(U.front.value,48);front(60,8);mo.portes[0].fermer();mo.portes[1].fermer();oi.centre(0,88);ambiance('petrifie',.2);R.lecon=0;R.peur=false;this.a=0;this.o=0;this.e=0;jouer('lycoris');intensite(0);
   const c=()=>al(-.4,.4),F=[['s',-3.6,83,'ciel'],['s',3.8,82,'montre'],['s',.2,95.4,'ciel'],['s',-8.8,92,'abri'],['s',9.4,91,'ciel'],['f',5.6,97.6,'tete'],['f',-5.4,98.6,'ciel'],['f',10.4,83.4,'montre'],['f',-10.8,80.2,'abri'],['t',-8,104.4,'ciel'],['t',8.4,102.2,'ciel'],['t',0,103.6,'ciel']];for(const[k,x,z,p]of F)fige(k,x,z,k=='t'?(R.garde??=porte(st({h:[-30,0,0]}))):pose(p),c());this.r=0;R.dense=0;if(!fa.la)fantome('debout',0,0,81.5)},
  maj(dt){const h=H(),z=h.pos.z,n=vifs();front(this.a<3?Math.max(R.fz,z-14):130,this.a<3?3:7);
   if(this.a==0&&(z>75.6||R.te>9)){this.a=1;this.ta=0;partir();fl.fin();oi.fuir(h.pos);for(const q of R.figes){const d=Math.atan2(h.pos.x-q.pos.x,h.pos.z-q.pos.z),t=Math.max(-1.1,Math.min(1.1,angle(q.cap,d)));plus(()=>{if(!q.fige)return;const p={...q.fige,h:[2,t*57,0],t:[q.fige.t[0]*.4,t*20,0]};for(let i=0;i<6;i++)q.afficher(p,.03);q.fige=p;son('brise',{v:.18,h:1.5})},.4+Math.random()*.6)}}
   // l'onde de pierre lui prend la moitié de sa vie : il va falloir la reprendre à quelqu'un
   if(this.a==1&&(this.ta+=dt)>1.1&&!this.o){this.o=1;const p=h.pv;h.pv=Math.min(h.pv,42);if(p-h.pv>1)ui.gain(Math.round(h.pv-p));U.rouge.value=1;h.ouf=.36;J.choc(.08,.03);bruit('impact',{v:.7});fx.onde(h.pos,7,.6);fx.poussiere(h.pos,10,.4,4)}
   if(this.a==1&&this.ta>2){this.a=2;lever(2);intensite(2);J.dif=R.facile;son('surprise')}
   if(this.a==2){const f=J.faible(h.pos);for(const q of EN)if(q.vivant&&q.etat=='faible'&&!q.scene){if(!su('exec',2)){q.lecon='acheve';q.faible=Math.max(q.faible,3)}else if(q.lecon=='acheve')q.lecon=false}
    if(n&&!su('exec',2)){dire(f?'acheve':'genou',{n:R.su.exec||0,m:2});if(f)geste('deux',f.os('head').add(V(0,.4*f.ech,0)),{fort:1})}
    if(!n&&R.te>4&&(this.tb=(this.tb||0)+dt)>.5){this.tb=0;if(!su('exec',2)&&this.e++<3&&lever(1,.7).length){}else{this.a=3;this.ta=0;bravo();montrer('f');if(h.fureur<67)h.fureur=67}}}
   if(this.a==3&&(this.ta+=dt)>1){this.a=4;this.t4=0;R.su.dirige=R.su.lie=0;J.dif=niveau();this.tr=2;const L=R.figes.filter(q=>q.fige&&q.type!='soldat').slice(0,3),S=R.figes.find(q=>q.fige&&q.type=='soldat');for(const q of[...L,S])q?.eveiller(J,1+al(0,.4));for(let i=0;i<2;i++)ombre(al(-9,9),al(80,96));R.figes=R.figes.filter(q=>q.fige)}
   // passer de l'un à l'autre, puis alterner esquive et coup : tant que ce n'est pas acquis, il en vient d'autres
   if(this.a==4){if(n)this.t4=0;const d=!su('dirige',2),l=!su('lie',3);if(!n);else if(d&&n>1)dire('dirige',{n:R.su.dirige||0,m:2});else if(l)dire('enchaine',{n:R.su.lie||0,m:3});if((d||l)&&n<(d?3:2)&&this.r<9&&(this.tr=(this.tr||0)-dt)<0){this.tr=1.1;this.r++;const a=J.camCap+al(-.9,.9),p=V(h.pos.x+Math.sin(a)*6,0,h.pos.z+Math.cos(a)*6);mo.pousser(p,.7,true);naitre(Math.random()<.6?'s':'o',Math.max(-16,Math.min(16,p.x)),Math.max(71,Math.min(105,p.z)),false)}}
   if(this.a==4&&!su('renvoi',2)&&!R.lecon&&EN.some(q=>q.vivant&&q.type=='soldat'&&q.arr>0&&q.menace!==null))R.lecon=1;
   if(this.a==4&&su('dirige',2)&&su('lie',3)&&h.fureur>=33.3&&!su('special')&&!J.faible(h.pos)&&EN.some(q=>q.vivant&&!q.absente&&q.pos.distanceTo(h.pos)<6)&&h.etat!='exec')dire('special',{p:2});
   if(this.a==4&&!n&&(this.t4+=dt)>1.6&&(this.r>=9||su('dirige',2)&&su('lie',3))){this.a=5;this.ta=0;J.soigner(60);intensite(0);fantome('montre',0,0,103,V(0,0,120))}
   // l'armée : tout ce qui reste de la foule, d'un seul coup. C'est elle qui va avoir peur
   if(this.a==5&&(this.ta+=dt)>1.6){this.a=6;this.ta=0;partir();R.peur=true;R.dense=2;montrer('p');lever(9,1.3);for(let i=0;i<3;i++)ombre(al(-12,12),al(78,100));for(const q of EN)if(q.vivant)q.cran=al(20,60);jouer('combat')}
   if(this.a==6&&n){this.ta+=dt;let b=99;for(const q of EN)if(q.vivant&&!q.absente)b=Math.min(b,q.pos.distanceTo(h.pos));if(this.ta>1.5&&(this.ta<7||J.faible(h.pos)&&J.effroi<60&&this.ta<26))dire('peur');else if(this.ta<45&&b>4.6)dire('poursuis')}
   if(this.a==6&&!vifs()&&this.ta>.5){this.a=7;R.dense=0;this.ta=0;J.soigner(100);jouer('lycoris');intensite(0);plus(()=>{mo.portes[1].ouvrir();bruit('grille');J.secouer(.012);fantome('marche',0,0,113,V(0,0,130));const x=h.pos.x,z=h.pos.z,c=x<0?-4.4:4.4;fl.chemin(z<92?[[x,0,z,c,0,Math.max(z+.5,84)],[c,0,Math.max(z+.5,84),c,0,93],[c,0,93,0,0,101],[0,0,101,0,0,113]]:[[x,0,z,0,0,Math.max(z+1,102)],[0,0,Math.max(z+1,102),0,0,113]],{avance:20});va(V(0,1.4,109),1)},1)}
   if(this.a==7&&z>Z.sortie+2.6)aller('pont')}},
 // ---- le vide : sauter, courir sur les murs, passer de l'un à l'autre. Les fleurs poussent sur les murs qui portent
 {nom:'pont',depart:[0,112],debut(re){vider();if(re)placer(0,112);U.front.value=Math.max(U.front.value,100);front(118,8);ambiance('vent',.7);ambiance('petrifie',.25);jouer('lycoris');intensite(1);R.peur=true;R.lecon=0;this.a=0;
   const g=[-1,0,0],d=[1,0,0];fl.chemin([[0,0,111,0,0,115.7],[0,0,121.4,1.5,0,126.4],[2.55,1.5,127.5,2.55,2.7,132,g],[2.55,2.7,132,2.55,2.4,137,g],[2.55,2.4,137,2.55,1.3,141.5,g],[1.6,0,142,1.5,0,146],[2.1,1.6,147,2.1,2.7,150.5,g],[2.1,2.7,150.5,2.1,2.7,153.5,g],[-2.1,2.4,155,-2.1,2.7,159,d],[-2.1,2.7,159,-2.1,1.4,164.5,d],[-1.4,0,165,0,0,171.4],[0,.2,172,0,4.4,172,[0,0,-1]],[0,4.6,172.6,0,4.6,180]],{avance:22,large:.42})},
  maj(dt){const h=H(),z=h.pos.z,m=h.mur?.q;front(Math.max(R.fz,z-7),6);if(this.a==0&&z>113.5){this.a=1;fantome('debout',0,0,125)}if(this.a==1&&z>121.5){this.a=2;partir();plus(()=>fantome('montre',1.2,0,143.6,V(3,2,132)),.7);va(V(1.6,1.6,140),1)}
   if(this.a==2&&z>141&&!h.mur){this.a=3;partir();plus(()=>fantome('montre',-.6,0,166.4,V(-2,2,156)),.7);va(V(0,1.4,164),1)}if(this.a==3&&z>163.5){this.a=4;partir();plus(()=>fantome('penche',0,4.6,174.6,V(0,0,160)),.6);va(V(0,4.4,175),1)}
   if(m=='mur'&&!this.m)R.su.mur=(R.su.mur||0)+1;if(this.m=='mur'&&!m&&h.tsaut<.1&&z>150){R.su.rebond=1;bravo()}this.m=m;
   if(!h.mur){if(z<116.4&&!h.air)dire('saute');else if(z>120.6&&z<128||z>141&&z<147.4)dire('mur');else if(z>164)dire('grimpe')}
   const bord=(a,b)=>z>a&&z<b&&!h.air&&!h.mur;if(bord(114.3,116.3)||bord(124.6,127.3)||bord(144.6,146.8))geste('espace',h.os('head').add(V(0,.4,0)));
   if(h.pos.y>4.3&&z>Z.terrasse+.4){bravo();aller('terrasse')}}},
 // ---- respirer, voir, comprendre qui regarde
 {nom:'terrasse',depart:[0,174,4.6],debut(re){vider();partir();if(re)placer(0,174,0,4.6);front(160,8);jouer('lycoris');intensite(0);ambiance('oiseaux',.4);ambiance('oeil',.35);this.a=0;R.lecon=0;plus(()=>fantome('debout',.9,4.6,188.6,V(3,0,240)),.8);if(re)fl.chemin([[0,4.6,174.5,0,4.6,187]])},
  maj(){if(this.a==0&&H().pos.z>184.2){this.a=1;panorama()}}},
 // ---- le géant : tout ce qui a été appris, d'un coup
 {nom:'parvis',depart:[0,194],debut(re){vider();for(const c of'vmfp')montrer(c);U.front.value=999;front(999,1);U.vie.value=0;U.casse.value=1;U.oR.value=.42;R.fixe=1;R.peur=true;R.lecon=0;J.dif=R.facile;if(re)placer(0,194);jouer('geant');ambiance('oeil',.6);ambiance('vent',.5);ambiance('oiseaux',0);this.a=0;this.sol=0;this.j=0;const q=this.q=naitre('s',0,214,true);q.naissance=re?0:9;q.cap=PI;q.pv0=q.pv=niveau()===R.facile?1700:2300;q.cuirasse=true;q.att=1.6;U.od.value.copy(HAUT);fl.fin()},
  maj(dt){const h=H(),q=this.q,ju=!!h.juche,d=D2(h.pos,q.pos.x,q.pos.z);if(ju&&!this.j){R.su.geant=(R.su.geant||0)+1;if(R.su.geant==1)bravo();fl.fin()}if(!ju&&this.j)this.sol=0;this.j=ju;if(!ju)this.sol+=dt;if(su('plante'))J.dif=niveau();
   if(q.vivant&&q.etat=='faible'){dire('finir',{p:3});geste('deux',q.os('spine01'))}
   else if(q.vivant&&!ju){if(R.te>1.2&&(!su('geant',3)||this.sol>7)&&this.sol>.6)dire('geant');if(d<11&&!h.air&&(!su('geant',2)||this.sol>7))geste('espace',q.os('spine01'));if(this.sol>.8&&!fl.tete&&(!su('geant',3)||this.sol>7)&&d>3.4)fl.chemin([[h.pos.x,0,h.pos.z,q.pos.x+(h.pos.x-q.pos.x)/d*2,0,q.pos.z+(h.pos.z-q.pos.z)/d*2]],{avance:24,large:.4})}
   else if(ju&&h.juche.t>h.juche.T){const s2=q.clip===ENNEMI.secoue&&q.etat=='frappe';if(s2&&q.reste<.95&&q.reste>0)dire('secoue',{p:3});else if(!su('plante',6))dire('nuque')}
   if(this.a==0&&q.pv<q.pv0*.62){this.a=1;for(let i=0;i<3;i++)ombre(al(-9,9),h.pos.z+al(-7,7))}if(this.a==1&&q.pv<q.pv0*.34){this.a=2;for(const x of[-9,9])naitre('f',x,al(204,220),false)}
   if(!q.vivant&&this.a<9){this.a=9;fl.fin();for(const o of EN)if(o.vivant&&!o.geant)o.paniquer(J,60);plus(()=>finale(),2.6)}}},
 {nom:'fin',debut(){},maj(){}}];
 // soldat au repos, fusil le long du corps
 function porte(p){return{...p,mr:[.16,-.62,.30],ml:[.10,-.50,.52],or:p.or,ol:p.ol}}
 // ================================================================ scènes
 const plan=(d,f,fin)=>({d,f,fin}),scene=(L,fin,o={})=>{R.cine={L,i:0,t:0,fin,...o};L[0].debut?.();ui.bandes(true)},vue=(p,c,fov=46,r=0)=>{cam.position.copy(p);cam.up.set(0,1,0);cam.lookAt(c);if(r)cam.rotateZ(r);if(Math.abs(cam.fov-fov)>.01){cam.fov=fov;cam.updateProjectionMatrix()}};
 const tenir=(p,x,y,z,cap,rx,dt,rz=0)=>{const h=H();h.pos.set(x,y,z);h.cap=cap;h.piv.rotation.set(rx,0,rz);h.piv.position.y=h.hh;h.tr.maj(null,false,dt);h.afficher(p,dt)};
 const plat=plateau(m,fx,ui,()=>H().pos);const secoue=(a,t)=>V(Math.sin(t*61)*a,Math.cos(t*53)*a,Math.sin(t*47+1)*a);
 function finir(){const c=R.cine;R.cine=null;matin_?.ranger();ui.file(0);ui.bandes(false);ui.noir(0,.35);tv.g.visible=false;tv.regler(0);H().piv.rotation.set(0,0,0);H().g.visible=true;H().tr.h=[];c?.fin?.()}
 let matin_=null;
 function ouverture(){const h=H(),Y=300,R0=tv.R;tv.g.position.set(0,Y,0);tv.g.visible=true;tv.oe.rotation.set(-.12,0,0);h.corps.vent=5;const sur=(a=.12)=>V(0,Y+R0*Math.cos(a)-.05,R0*Math.sin(a)),B=h.nom=='brother'?'L':'R';let brise=0,imp=0;
  /* son monde à lui, mort de la même façon. Personne ne l'explique */const x0=-1.2;let om=null,gx=0;
  const mort=()=>{U.recit.value=1;U.vie.value=0;U.casse.value=1;U.front.value=999;front(999,1);U.od.value.copy(HAUT);U.oR.value=.42;U.pup.value=.14;tv.g.visible=false;tv.regler(0);m.ambiance({cle:['#ffcfa0',1.5],chaud:['#ff9a5e',.8],froid:['#7a86c8',.7],voute:['#7a6a78','#2c2428',.8]})},VB=2*O.marcheB.S/(O.marcheB.appui*O.marcheB.T);
  const pas=(z,dt,v)=>{const T0=O.marcheB.T;h.phase+=v*dt/(VB*h.corps.U*T0);return direct(M.marcheB(((h.phase%1)+1)%1*T0),'L')},zoom=(t,a,b,d=.15)=>a+(b-a)*(t<=0?0:t<d?1-Math.pow(1-t/d,3):1),oeil=V(0,70,190),DZ=1.12;
  const S1=[[2.0,198.4,'recule'],[2.0,205.4,'ciel2'],[2.0,208.4,'terre'],[-3.9,199.4,'crie'],[-3.3,203.2,'ciel'],[-4.4,206.2,'tend'],[-3.2,209.2,'f3'],[-6.2,201.8,'terre'],[-6.6,207.6,'ciel2'],[-5.4,211.6,'recule'],[2.8,212.4,'f5']];
  const aube=h.nom=='brother'?matin_??=matin({m,U,fx,fa,cam,H,tenir,vue,ui}):null;if(aube){ui.noir(1,0)}
  scene([...(aube?.plans||[]),
   // il la suit. Les statues, il ne les regarde plus. Les ombres, si
   {d:10.6,K:[[0,[4.6,1.5,197.6],[-1.0,1.35,199.3],44],[5.6,[4.3,1.4,203.8],[-1.2,1.35,204.4],42],[10.6,[3.4,1.3,208.9],[-1.0,1.4,208.9],42]],debut(){mort();for(const[x,z,q]of S1)gens.ajouter({k:gens.liste.length%6,x,z,cap:al(-2,2),cyc:[q]});gens.neuf=1;ui.noir(1,0);plus(()=>ui.noir(0,1.4),.1);ambiance('vent',.7,.6);om=naitre('o',-3.1,203.1,false);if(om){om.dt0=0;om.naissance=1;om.absente=false;om.mo='arme';om.etat='marche';om.cap=1.2}gx=0},f(t,k,dt){const z=197.6+t*DZ,g=z+2.7;fa.montrer('marche',V(-.7,0,g),0,true);
     // cachée derrière une statue, elle passe la tête, le voit, et le regrette
     if(om&&om.g){const s_=pas01(2.2,2.8,t)-pas01(3.7,3.95,t);om.t+=dt;om.v=0;om.absente=t<2.15||t>4.0;om.pos.set(-3.9,0,203.2+.72*s_);om.cap=1.4;om.mo='arme';om.poser(dt*.5,J)}
     const u=pas01(4.55,4.75,t)*(1-pas01(5.35,5.8,t));let p=pas(z,dt,DZ);if(u>0)p=mix(p,{...p,mr:[.78,-.12,.10],or:[[1,.05,.05],[0,1,0]],er:[.2,-1,-.3]},u);tenir(p,x0,0,z,0,0,dt);
     if(t>4.86&&!gx){gx=1;const c=h.canon?.()||{p:h.os('wrist_R'),d:V(-1,0,0)};const o=om?.pts?.[2]?.clone()||V(-3.9,1.3,203.3);fx.tir(c.p,o);fx.eclat(c.p,.8,['#ffffff','#ffc24a'],.09);son('tir');for(let i=0;i<4;i++)part.encre?.(V(-3.9+al(-.3,.3),.6+i*.35,203.3),20,1.3);if(om){om.vivant=false;om.g&&(om.g.visible=false)}son('ombre',{v:.5,h:.7})}}},
   // elle montre le ciel
   {d:2.6,fondu:.5,K:[[0,[-.2,.75,205.2],[-.7,2.3,214],52],[2.6,[-.3,.85,205.8],[-.6,6.2,216],54]],debut(){fa.montrer('montre',V(-.2,0,211.2),0)},f(t,k,dt){const u=1-pas01(.5,.9,t);tenir(mix(direct(garde[h.nom](t)),pas(0,dt,DZ*u),u),x0,0,208.4+.7*Math.min(1,t/.9),0,0,dt)}},
   {d:1.0,debut(){bruit('coeur');fa.cacher(true)},f(t){vue(oeil,oeil.clone().addScaledVector(HAUT,30),zoom(t-.1,56,30))}},
   {d:1.1,debut(){parler('halete',{p:3})},f(t,k,dt){const g=direct(garde[h.nom](t));tenir({...g,h:[g.h[0]-20,g.h[1],g.h[2]]},x0,0,209.1,0,0,dt);const p=h.os('head');vue(V(p.x+.12,p.y+.10,p.z+1.7),p,zoom(t-.15,42,14))}},
   // l'oeil a compris. Il regarde ailleurs, l'air de rien
   {d:1.5,debut(){bruit('coeur',{v:.7});R.fixe=1},f(t){U.pup.value=.14-.09*pas01(.25,.36,t);R.loin=.55*pas01(.75,.95,t);vue(oeil,oeil.clone().addScaledVector(HAUT,30),30)},fin(){m.ambiance();R.fixe=0;R.loin=0;U.oR.value=.30;U.pup.value=.20;U.od.value.copy(BAS);U.front.value=-99;front(-99,99);ambiance('vent',0,.3);if(om){om.vivant=false;om.g&&(om.g.visible=false)}peupler()}},
   {d:4.2,debut(){tv.g.visible=true;U.vie.value=0;U.casse.value=5;U.recit.value=1;tv.regler(1,V(0,Y+12,0),V(0,0,-62),V(30,24,80));ambiance('chute',.8,1.2);ambiance('oeil',.8);ui.noir(1,0);plus(()=>ui.noir(0,1.6),.15);parler('halete',{p:3});fa.montrer('debout',sur(.10).add(V(.95,-.02,.9)),0)},f(t,k,dt){const p=sur();tenir(plongeon(h.nom,true),p.x,p.y-.02,p.z,0,.10,dt);h.corps.vent=5;const c=V(-1.9+k*.5,Y+R0+1.15+k*.25,3.0+k*.9).add(secoue(.012,t));vue(c,V(.55,Y+R0+.66,1.6),46-k*3,-.05);if(t>2.2&&!this.v){this.v=1;parler('halete',{p:3})}}},
   {d:3.0,debut(){U.vite.value=.6},f(t,k,dt){const p=sur();tenir(plongeon(h.nom,true),p.x,p.y-.02,p.z,0,.10,dt);tv.oe.material.uniforms.regard.value.set(.25*Math.sin(t*1.2),-.25+.5*k);tv.oe.material.uniforms.pup.value=.24-.07*k;vue(V(9-k*7,Y+3+k*9,47-k*13).add(secoue(.05,t)),V(0,Y+5.5,0),42,.06-.1*k)}},
   {d:2.1,debut(){this.pl=miroirCiel();},f(t,k,dt){const p=sur(),g=lisse(k);tenir(mix(plongeon(h.nom,true),direct(garde[h.nom](t)),lisse(t/.5)*.6),p.x,p.y-.02,p.z,0,.12,dt);h.corps.vent=5;this.pl.position.set(0,Y+12,150*(1-k*k)+9);this.pl.material.uniforms.k.value=smooth(.55,1,k);vue(V(.75-g*.2,Y+R0+1.75,-1.7+g*.5).add(secoue(.02+.03*k,t)),V(-.1,Y+R0+1.35,8),50+k*10,.04);if(t>.7&&!this.f){this.f=1;fa.cacher();bruit('fissure',{v:.9})}},fin(){this.pl?.removeFromParent();this.pl?.geometry.dispose()}},
   {d:4.4,debut(){bruit('cielbrise',{v:1.1});ui.eclair();U.vie.value=1;U.casse.value=.55;tv.g.visible=false;tv.regler(1,V(0,150,0),V(0,34,4),V(16,40,16));ambiance('oeil',.2);ambiance('chute',1,.2);mo.entier.visible=true;fa.cacher(true)},f(t,k,dt){const y=150-k*k*95-t*5;tv.regler(1,V(0,y,-2),null,null);const rx=-1.15+Math.sin(t*.9)*.35,p={...enLair(h.nom,-6),ml:[.30,.52,.42],mr:[.62,.10,-.10]};tenir(p,Math.sin(t*.8)*.5,y,0,.4+t*.35,rx,dt,.25*Math.sin(t*1.3));h.corps.vent=5;const b=V(.4+Math.sin(t*.8)*.5,y+1.0,1.55);if(t<2.7)fa.montrer('montre',b,PI,true);else fa.cacher();vue(V(2.2-k*1.6,y+4.2+k*2.4,-1.9-k*.6).add(secoue(.03,t)),V(.1,y-.2,.9+k*.5),52+k*8,-.15+k*.3)},fin(){mo.entier.visible=false}},
   {d:3.6,debut(){tv.regler(0);fa.cacher(true);U.casse.value=0;ambiance('chute',0,.15);ambiance('oeil',0,.1);ambiance('oiseaux',.9,.1);oi.centre(0,18);h.g.visible=false;trait.visible=false},f(t,k,dt){vue(V(1.3,.62,-8.6).add(secoue(t>2.45?.10*Math.exp(-(t-2.45)*3):0,t*2)),V(0,4.9,10),58);if(t>.9&&!brise){brise=1;bruit('cielbrise',{v:1});oi.fuir(V(0,16,10));ambiance('oiseaux',0,.6)}if(brise)U.casse.value=Math.min(.42,(t-.9)*.55);
     if(t>1.75){const q=Math.min(1,(t-1.75)/.7),a=V(U.od.value.x*150,U.od.value.y*150,U.od.value.z*150),b=a.clone().multiplyScalar(1-q*q),c=a.clone().multiplyScalar(Math.max(0,1-Math.max(0,q-.16)**2*1.0)*1.0);trait.visible=q<1;trait.position.copy(b).lerp(c,.5);trait.scale.set(.35,.35,Math.max(.3,b.distanceTo(c)));trait.lookAt(c)}
     if(t>2.45&&!imp){imp=1;trait.visible=false;bruit('impact',{v:1.2});ui.eclair();U.cratere.value=3;fx.poussiere(V(0,.2,0),20,1.2,7);fx.debris(V(0,.2,0),V(0,9,0),60,.04,.16,3,4);J.enc=.10}},fin(){ui.noir(1,0)}},
   {d:1.5,debut(){ui.noir(1,0);ambiance('vent',.25);parler('mal',{p:3})},f(){}}],()=>aller('reveil'),{passable:true})}
 const pas01=(a,b,x)=>lisse((x-a)/(b-a));const smooth=(a,b,x)=>lisse((x-a)/(b-a));
 // ce qui tombe du ciel
 const trait=new T.Mesh(new T.BoxGeometry(1,1,1),new T.MeshBasicMaterial({color:new T.Color(10,6.4,2.4)}));trait.visible=false;fx.groupe.add(trait);
 // l'envers du ciel : un miroir immense où l'on se voit arriver
 function miroirCiel(){const o=new T.Mesh(new T.PlaneGeometry(420,300),new T.ShaderMaterial({uniforms:{k:{value:0},tps:U.tps},vertexShader:'varying vec2 u;void main(){u=position.xy;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 u;uniform float k,tps;vec2 h2(vec2 p){p=vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3)));return fract(sin(p)*43758.5);}void main(){vec2 g=u*.10,i=floor(g),f=fract(g);float a=9.,b=9.;vec2 id;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 q=vec2(x,y),e=q+h2(i+q)-f;float d=length(e);if(d<a){b=a;a=d;id=i+q;}else if(d<b)b=d;}float r=h2(id).x,l=length(u);vec3 c=mix(vec3(.07,.25,.33),vec3(.42,.72,.82),clamp(.5+u.y*.012+(r-.5)*.5,0.,1.));c=mix(c,vec3(.95,.99,1.),step(.93,fract(dot(u,vec2(.021,.013))+r*.7))*.55);float w=(b-a),s=k*46.;if(l<s)c=mix(c,vec3(1.),step(w,.05+.16*(1.-l/s)));else c=mix(c,vec3(.03,.10,.14),step(w,.018));gl_FragColor=vec4(pow(c,vec3(2.2))*10.,1.);}`}));o.rotation.y=PI;fx.groupe.add(o);return o}
 function reveil(){const h=H();let q=null,frappe=false;const couche=dt=>{const p=st0();tenir(p,0,.13-h.hh*0,0,0,-1.50,dt)},st0=()=>{const p=direct(garde[h.nom](R.te));return{...p,c:[0,-.02,0],b:[0,0,0],t:[4,0,0],h:[12,8,0],ml:[.62,-.42,-.10],mr:[.66,-.36,-.06],pl:[.13,.02,.06,14,38],pr:[.12,.16,.22,-8,30]}};
  const bas=dt=>{const g=h.hh;couche(dt);h.piv.position.y=.15;h.maj3d()};
  scene([
   {d:3.4,debut(){ui.noir(1,0);ui.paupieres(1,0);plus(()=>{ui.noir(0,.3);ui.paupieres(.55,1.0)},.3);plus(()=>ui.paupieres(1,.22),1.7);plus(()=>ui.paupieres(.12,.8),2.0);fa.montrer('penche',V(.62,0,-1.05),V(0,0,-.75));bruit('fantome',{v:.7});plus(()=>parler('souffle',{p:3}),.8)},f(t,k,dt){bas(dt);vue(V(-.95+k*.12,.62+k*.05,-.35),V(.28,.50,-.98),50,.12)}},
   {d:.55,debut(){ui.paupieres(1,.16);bruit('coeur')},f(t,k,dt){bas(dt)},fin(){fa.cacher(true);q=naitre('o',0,1.9,false);q.dt0=0;q.naissance=1;q.absente=false;q.mo='arme';q.cap=PI;q.etat='marche';son('ombre');son('surprise')}},
   // le temps se retient tant que le joueur n'a pas frappé
   {d:1e9,debut(){ui.paupieres(0,.12);ambiance('oeil',.5,.3)},f(t,k,dt){bas(dt);const l=Math.min(1,t/.35),z=1.9-lisse(t/.5)*.72-Math.min(.22,t*.03);q.pos.set(0,0,z);q.cap=PI;q.mo='arme';q.v=0;q.y=.12;q.t+=dt;q.poser(dt*.5,J);const c=V(-.62-.02*t,.86,-1.75+.02*Math.min(t,4)).add(secoue(.006,t));vue(c,V(.10,.72,1.2),48-Math.min(5,t),.07);if(t>.45){geste('cd',q.pts[2].clone(),{fort:1});dire('frappe')}
     if(frappe||t>14)R.cine.suite=true}}],()=>{h.piv.rotation.set(-1.2,0,0);h.bascule=-1.25;h.pos.set(0,0,0);h.cap=0;J.camCap=0;J.pente=-.10;R.su.coup=1;const L=h.tirage.exec,g=L.suivant.bind(L);L.suivant=()=>{L.suivant=g;return ARTS[h.nom].exec[0]};q.surprendre();h.etat='libre';h.air=false;h.passer('leve',.12);R.titre=true;R.jeu.recadrer(h.pos,0,.75);h.executer(q,J);aller('cour')},{passable:false,commande(c){if(c.q=='coup'||c.q=='special')frappe=true}})}
 function panorama(){const h=H();let g=0;h.raz2?.();const x0=h.pos.x,z0=h.pos.z;h.vloc=0;h.mur=null;h.air=false;
  scene([
   {d:5.2,debut(){fl.fin();intensite(0)},f(t,k,dt){const x=x0+(-.35-x0)*lisse(t/1.6),z=z0+(188.4-z0)*lisse(t/1.6),w=t<1.6;const T0=O.marcheB.T;h.phase+=dt/T0;tenir(w?mix(direct(garde.brother(t)),direct(M.marcheB(((h.phase%1)+1)%1*T0),'L'),.9*Math.min(1,(1.6-t)*4)):direct(garde[h.nom](t)),x,4.6,z,0,0,dt);if(t<.1)fa.montrer('debout',V(.62,4.6,188.6),0);const e=lisse(k);vue(V(x0*.4*(1-e)+.25+e*.7,6.2+e*.9,180.9+e*1.9),V(.2+e*.9,6.0+e*2.6,200),50+e*4)}},
   {d:4.6,debut(){bruit('cielbrise',{v:1.1});front(420,60);ambiance('petrifie',.8,.2);ambiance('oiseaux',0,.3);ambiance('oeil',.8,2);oi.centre(0,215);plus(()=>oi.fuir(V(0,6,205)),.3)},f(t,k,dt){tenir(direct(garde[h.nom](t+5)),-.35,4.6,188.4,0,0,dt);{const u=lisse((t-.2)/3.4);U.od.value.copy(BAS).lerp(HAUT,u).normalize()}U.casse.value=.42+.58*lisse(t/2.2);U.vie.value=1-lisse((t-.4)/2.6);U.oR.value=.30+.12*lisse(t/3);U.pup.value=.20-.07*lisse((t-2.2)/.5);R.fixe=lisse((t-1.6)/.6);vue(V(.95-k*.4,7.1-k*1.5,182.8+k*1.0).add(secoue(.05*Math.exp(-t),t)),V(.3,8.2+lisse(t/3.2)*6.6,198),54+k*6);if(t>2.6&&!g){g=1;fa.montrer('montre',V(.62,4.6,188.6),0)}}},
   {d:3.8,debut(){jouer('geant');fa.cacher();const q=this.q=naitre('s',0,214,true);q.naissance=9;q.cap=PI;q.etat='marche';for(let i=0;i<4;i++)q.afficher(direct(ENNEMI.genou(1)),.03)},f(t,k,dt){const q=this.q;q.t+=dt;q.fk=1;q.afficher(mix(direct(ENNEMI.genou(1)),direct(ENNEMI.attente(q.t)),lisse((t-.7)/1.9)),dt);tenir(direct(garde[h.nom](t+9)),-.35,4.6,188.4,0,0,dt);if(t>.7&&t<2.6&&Math.random()<dt*30){fx.debris(q.os(['spine01','head','wrist_L','wrist_R'][Math.random()*4|0]),V(0,1,0),4,.05,.2,3,3);if(Math.random()<.3){son('roc',{v:.6});bruit('petrifie',{v:.2})}}if(t>1.7&&!this.b){this.b=1;son('pasgeant');bruit('impact',{v:.8})}vue(V(-1.5+k*.3,6.0,184.6-k*.3).add(secoue(t>1.7?.05*Math.exp(-(t-1.7)*2):0,t)),V(.2,7.4+lisse((t-.7)/1.9)*1.2,214),46)}}],()=>{fa.cacher();h.pos.set(-.35,4.6,188.4);h.cap=0;h.etat='libre';J.camCap=0;J.pente=-.05;R.jeu.recadrer(h.pos,0);aller('parvis')},{passable:true})}
 function finale(){const h=H();if(h.etat=='exec'||h.juche||h.air){plus(()=>finale(),.25);return}vider();h.act=null;h.etat='libre';h.vloc=0;jouer('lycoris');intensite(0);ambiance('oeil',.9,1.5);const x=Math.max(-7,Math.min(7,h.pos.x)),z=Math.max(203,Math.min(219,h.pos.z)),c=h.cap,cp=Math.atan2(-x,Z.fin-z),gx=x*.12+1.1;bruit('fantome');
  scene([
   // elle est là, au seuil ; il est loin derrière elle
   {d:3.6,debut(){fa.montrer('debout',V(gx,.05,Z.fin-3.4),V(x,0,z))},f(t,k,dt){tenir(direct(garde[h.nom](t)),x,0,z,cp,0,dt);vue(V(gx+.85-k*.2,1.02,Z.fin-1.95),V(gx*.25+x*.5,.98,z),40-k*3)}},
   {d:1.6,f(t,k,dt){tenir(direct(garde[h.nom](t+4)),x,0,z,cp,0,dt);if(t>.5&&!this.p){this.p=1;fa.cacher();bruit('fantome',{v:.5,h:1.25})}vue(V(gx+.65,1.02,Z.fin-1.95),V(gx*.25+x*.5,.98,z),37)}},
   // et l'oeil, au-dessus de tout
   {d:4.2,f(t,k,dt){tenir(direct(garde[h.nom](t+6)),x,0,z,cp,0,dt);const a=V(Math.sin(cp),0,Math.cos(cp)),e=lisse(k);vue(V(x-a.x*(2.6+e*2.4)+.9,.55,z-a.z*(2.6+e*2.4)),V(x+a.x*6,3.2+e*5.4,z+a.z*6),58+e*8);U.pup.value=.13+.10*lisse((t-2.4)/.4);if(t>2.4&&!this.c){this.c=1;bruit('coeur')}}},
   {d:3.4,debut(){bruit('coeur');ui.carte('Ruins Wrath','');bruit('titre',{v:1.1});J.enc=.12},f(t,k,dt){tenir(direct(garde[h.nom](t+9)),x,0,z,cp,0,dt);const a=V(Math.sin(cp),0,Math.cos(cp));vue(V(x-a.x*5+.9,.55,z-a.z*5),V(x+a.x*6,8.6,z+a.z*6),66-k*2)}}],()=>{ui.noir(1,.8);plus(()=>ui.suivant?ui.suivant():ui.fin(),1.0);aller('fin')},{passable:false})}
 // ================================================================ déroulement
 const aller=(n,re)=>{R.i=typeof n=='number'?n:E.findIndex(q=>q.nom==n);if(R.i>1)try{E[R.i].nom=='fin'?localStorage.rw_etape='bete':localStorage.rw_etape=E[R.i].nom=='souvenir'?'place':E[R.i].nom}catch{}R.te=0;R.apres=re?[]:R.apres;E[R.i].debut(re)};
 Object.assign(R,{jeu:null,apres:[],dif:J.dif,chutes:0,fz:-99,fv:9,cr:0,cv:9,g:null,vers:null,fa,oi,tv,E,aller,trait,
  demarrer(ou){R.actif=true;peupler();U.recit.value=1;R.don=0;R.chutes=0;U.oR.value=.30;U.pup.value=.20;U.od.value.copy(BAS);R.fixe=0;silence(.2);if(J.dif!==R.facile)R.dif=J.dif;J.dif=R.facile;R.apres=[];R.morts={};R.rates=0;R.titre=false;fl.net();ui.consigne(null);fa.cacher(true);const i=ou?E.findIndex(q=>q.nom==ou):0;if(i>1){U.casse.value=.42;R.su={exec:2,marche:1};ui.noir(1,0);ui.noir(0,.8);R.cine=null;ui.bandes(false);H().piv.rotation.set(0,0,0);aller(i,true);J.camCap=0;J.pente=-.05}else aller(0)},
  arreter(){R.actif=false;gens.vider();gens.montrer(false);foule=[];R.dense=0;R.cine=null;ui.film(false);fl.net();ui.consigne(null);intensite(0);U.recit.value=0;silence(.6);fa.cacher(true);trait.visible=false;tv.regler(0);tv.g.visible=false;oi.o.visible=false;J.dif=R.dif;ui.bandes(false);ui.noir(0,0);ui.paupieres(0,0);ui.geste(null);for(const c of'vmfp')montrer(c)},
  /** Repart du dernier point : la même situation, sans refaire le chemin. */
  reprendre(){ui.film(false);const n=E[R.i].nom;R.morts[n]=(R.morts[n]||0)+1;R.rates=0;ui.noir(0,.5);R.cine=null;ui.bandes(false);aller(R.i,true)},
  passer(){const c=R.cine;if(!c?.passable||c.t+(c.i?9:0)<.6)return;for(let i=c.i;i<c.L.length;i++)c.L[i].fin?.();R.apres=[];ui.sous?.(null);ui.noir(0,.2);ui.paupieres(0,0);U.casse.value=Math.max(U.casse.value,E[R.i].nom=='terrasse'?1:.42);finir()},
  commande(c){R.cine?.commande?.(c)},
  evt(q,k,paree){const plus1=n=>{R.su[n]=(R.su[n]||0)+1};if(q=='exec'){if(!R.titre)plus1('exec')}else if(q=='tir'||q=='special'||q=='elan')plus1(q);else if(q=='dirige'||q=='lie'){plus1(q);const n=R.su[q];if(E[R.i].nom=='place'&&E[R.i].a==4&&(q=='dirige'?n<3:n<4&&su('dirige',2)))bravo()}else if(q=='charge'){plus1('charge');if(k?.lecon=='fonce'){k.lecon=false;bravo()}}
   else if(q=='parfait'){R.rates=0;plus1(paree?'parade':'esquive');R.lecon=Math.max(0,R.lecon-1);if((k?.lecon=='esquive'||k?.lecon=='rouge')&&!paree)k.lecon='contre';else if(k)k.lecon=false;bravo()}else if(q=='contre'){plus1('contre');R.lecEsq=0;if(k)k.lecon=false;bravo()}
   else if(q=='brise'&&R.titre){R.titre=false;J.enc=.9;ui.titre();bruit('titre',{v:1.25});R.pause=1.15}else if(q=='touche'){R.rates++;if(E[R.i].nom=='passage')R.lecon=2;else if(R.rates>1&&R.te>2)R.lecon=1}else if(q=='plante'||q=='renvoi')plus1(q)},
  /** Pendant qu'une leçon retient le temps, seul le geste demandé passe. */
  filtre(c){const a=R.att;if(!a||R.cine||c.q=='recharge')return false;const ok=a=='esquive'?c.q=='esquive'&&c.dir[1]<=0:a=='secoue'?c.q=='saut':c.q=='coup';if(!ok)ui.refus();return!ok},
  /** Part du temps qui s'écoule : arrêté à la première leçon, ralenti à la deuxième, normal ensuite. */
  tempo(){const h=H();R.att=null;if(R.cine)return 1;if(R.pause>0)return .05;if(!h.vivant||h.etat=='exec'){R.gel=0;return 1}
   if(R.lecEsq&&h.contre>0&&h.etat=='libre'&&J.auteur?.vivant&&!J.auteur.scene){R.att='contre';dire('contre',{p:4});geste('cd',J.auteur.os('spine01'),{fort:1});return R.lecEsq>1?.004:.45}
   if(R.lecon&&!h.garde&&!h.juche&&!h.mur&&!(h.contre>0)&&h.etat!='esquive')for(const q of EN){const r=q.menace,l=q.lecon,es=l=='esquive'||l=='rouge',tir=!l&&q.arr>0&&q.type=='soldat';if(r===null||l&&l!='pare'&&!es||r>q.fen*(es?.72:.96)||q.pos.distanceTo(h.pos)-q.rayon>(q.arr>0?30:l=='rouge'?9:l?6.5:2.7))continue;R.gel=(R.gel||0)+1/60;if(l)R.att=es?'esquive':l;else if(R.gel>4)return 1;dire(l||(tir&&!su('renvoi',2)?'renvoie':'reflexe'),{p:4,...(l?R.prog:{})});geste(es?'qq':'cd',q.os('spine01'),{fort:1});return R.lecon>1&&l?.004:.22}
   R.gel=0;const n=E[R.i].nom;if(n=='place'&&E[R.i].a==2&&!su('exec')&&h.etat=='libre'&&J.faible(h.pos))return .16;
   if(n=='pont'&&h.mur?.q=='mur'&&h.pos.z>151.7&&h.pos.z<155.4){dire('rebond',{p:3});geste('espace',h.os('head').add(V(0,.4,0)));if(!su('rebond'))return .16}
   if(n=='parvis'&&h.juche&&h.juche.t>h.juche.T+.05){const q=h.juche.k;if(!su('plante')){geste('cd',h.os('head').add(V(0,.5,0)),{fort:1});return .25}if(q.clip===ENNEMI.secoue&&q.etat=='frappe'&&!q.touche&&q.reste<.5&&!su('evade',2)){R.att='secoue';dire('secoue',{p:4});geste('espace',h.os('head').add(V(0,.5,0)),{fort:1});return su('evade')?.2:.01}}
   return 1},
  avant(dt){const h=H();R.te+=dt;R.pause=(R.pause||0)-dt;if(R.pause>.25)J.enc=.1;for(let i=0;i<R.apres.length;i++){const a=R.apres[i];if((a.t-=dt)<=0){R.apres.splice(i--,1);a.f()}}R.g=null;R.c=null;R.aide=R.i<6||E[R.i].nom=='place'&&E[R.i].a<5||R.lecon>0;
   if(gens.neuf){gens.neuf=0;for(const p of gens.liste)if(reste(p.pos.x,p.pos.z)<.2){p.etat='pierre';p.gel=1;p.n=p.cyc[0]}}
   gens.maj(dt);gens.dessiner(U.tps.value,cam.position);
   const f=U.front;f.value+=Math.max(-R.fv*dt*3,Math.min(R.fv*dt,R.fz-f.value));U.cratere.value+=Math.max(-R.cv*dt,Math.min(R.cv*dt,R.cr-U.cratere.value));
   // l'oeil suit le combattant ; quand il l'a trouvé, il ne le lâche plus
   {const c=Math.cos(J.camCap),t=performance.now()/1000,k=R.fixe||0;U.regard.value.set((R.loin||0)+(Math.sin(t*.7)*.16+Math.sin(t*1.9)*.04)*(1-k)+h.pos.x*-.006*k,(-.18+Math.sin(t*.5)*.06)*(1-k)-.34*k)}
   if(!R.cine){const d=J.dir(),ju=!!h.juche;R.dist+=h.vloc*dt;if(h.juche?.fait&&!R.fait)R.su.plante=(R.su.plante||0)+1;R.fait=!!h.juche?.fait;if(R.ju&&!ju&&E[R.i].q?.clip===ENNEMI.secoue)R.su.evade=(R.su.evade||0)+1;R.ju=ju;
    // une statue encore figée qu'on frappe se réveille ; on ne passe pas à travers la foule
    for(const q of R.figes)if(q.fige){const d=D2(h.pos,q.pos.x,q.pos.z);if(h.etat=='coup'&&d<1.7&&E[R.i].nom=='place'&&E[R.i].a>1)q.eveiller(J,.5);if(d<.6&&h.pos.y<1.5){const k=(.6-d)/(d||.01);h.pos.x+=(h.pos.x-q.pos.x)*k;h.pos.z+=(h.pos.z-q.pos.z)*k}}for(const q of foule){const d=D2(h.pos,q.x,q.z);if(d<.5&&h.pos.y<1.5){const k=(.5-d)/(d||.01);h.pos.x+=(h.pos.x-q.x)*k;h.pos.z+=(h.pos.z-q.z)*k}}
    E[R.i].maj(dt);
    // le vide : on revient au dernier appui sûr
    if(h.vivant&&h.pos.y<-7&&!R.tombe){R.tombe=.55;R.chutes++;ui.noir(1,.22);h.pv=Math.max(12,h.pv-8);bruit('eclats')}if(R.tombe>0&&(R.tombe-=dt)<=0){R.tombe=0;const p=R.sur.clone(),f=h.fureur,v=h.pv,m=h.mun;h.raz();h.pos.copy(p);h.fureur=f;h.pv=v;h.mun=m;h.cap=J.camCap=0;R.jeu.recadrer(p,0);ui.noir(0,.35)}
    if(!h.air&&!h.mur&&!h.juche&&h.vivant&&h.etat=='libre'&&(R.ts=(R.ts||0)+dt)>.12&&h.pos.y>-1){R.ts=0;const p=h.pos;if(!mo.trous.some(o=>p.x>o.x0-1.1&&p.x<o.x1+1.1&&p.z>o.z0-1.1&&p.z<o.z1+1.1))R.sur=p.clone()}
    if(R.vers){const q=R.vers;q.t-=dt;if(q.t<=0||Math.abs(e.dx)>9||d.actif&&h.vloc>1)R.vers=null;else{const a=Math.atan2(q.p.x-h.pos.x,q.p.z-h.pos.z);J.camCap+=angle(J.camCap,a)*(1-Math.exp(-3.4*dt));J.pente+=(Math.atan2(q.p.y-1.7-h.pos.y,D2(h.pos,q.p.x,q.p.z))*.7-.05-J.pente)*(1-Math.exp(-2.6*dt))}}
    // des rappels, seulement quand ils servent : reprendre de la vie, combler la distance
    if(R.i>3){const q=J.faible(h.pos);if(q&&!q.geant&&h.pv<45&&!(E[R.i].nom=='place'&&E[R.i].a<3)&&h.etat!='exec'&&!h.juche){dire('acheve',{p:2});geste('deux',q.os('head').add(V(0,.4*q.ech,0)))}
     if(E[R.i].nom=='place'&&E[R.i].a<6&&!su('charge',4)){let b=99;for(const q of EN)if(q.vivant&&!q.absente&&q.naissance>q.dt0)b=Math.min(b,q.pos.distanceTo(h.pos));R.loin=b>5.5&&b<16&&h.etat=='libre'?(R.loin||0)+dt:0;if(R.loin>1.1)dire('fonce',{p:.5})}}}
   oi.o.visible=true},
  camera(dt){const c=R.cine;if(!c)return false;const p=c.L[c.i];c.t+=dt;const su=c.L[c.i+1],tt=Math.min(c.t,p.d);p.f?.(tt,Math.min(1,c.t/p.d),dt);plat.plan(p,tt,su);if(c.t>=p.d||c.suite){c.suite=false;if(su)plat.coupe(su);p.fin?.();if(++c.i>=c.L.length)finir();else{c.t=0;su.debut?.();su.f?.(0,0,.001);plat.plan(su,0,c.L[c.i+1])}}return true},
  apres_(dt){fl.maj(dt,H().pos,H().vloc,E[R.i].nom=='parvis'&&!R.cine&&E[R.i].q?.vivant&&!H().juche&&!(H().etat=='exec'&&H().ex?.geant)?E[R.i].q:null);{const c=R.c&&H().vivant?R.c:null;ui.consigne(c&&CONSIGNES[c.id],c?.id,c?.n,c?.m)}fa.maj(dt);oi.maj(dt);tv.maj(dt);mo.vivre(dt,U.tps.value);const g=R.g;if(!g||!H().vivant){ui.geste(null);return}let x=.5,y=.68;if(g[1]){const v=g[1].clone().project(cam);if(v.z<1){x=Math.max(.12,Math.min(.88,(v.x+1)/2));y=Math.max(.16,Math.min(.80,(1-v.y)/2))}}ui.geste(g[0],g[2]?.fort?Math.min(.9,x+.085):x,y,g[2]?.fort)},
  mort(){ui.noir(1,.9)}});Object.defineProperties(R,{etape:{get:()=>E[R.i].nom},biais:{get:()=>R.cine?0:R.titre?.75:R.gel>0||R.att=='contre'?(E[R.i].nom=='passage'?.5*Math.max(-1,Math.min(1,H().pos.x*1.4)):.62):0}});return R}
