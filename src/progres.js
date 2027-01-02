// Ce que le jeu retient d'une partie à l'autre : exploits, notes de chapitre, meilleures traversées, teintes. Et leurs écrans.
import{langue}from'./langue.js';
const CLE='rw_progres',vide=()=>({f:{},c:{},n:{},run:{},t:{},p:[],ex:{}});let D=vide();try{D={...D,...JSON.parse(localStorage[CLE]||'{}')}}catch{}
let sale=false,te=0;const garder=()=>{clearTimeout(te);te=setTimeout(()=>{try{localStorage[CLE]=JSON.stringify(D)}catch{}},400)},tr=(en,fr)=>langue()=='fr'?fr:en,$=i=>document.getElementById(i),c=k=>D.c[k]||0;
export const MOTS={en:['','Dusty','Cracked','Brutal','Atrocious','Savage','Wrath'],fr:['','Poussière','Fêlé','Brutal','Atroce','Sauvage','Colère']};const LET=['–','D','C','B','A','S','W'];
/** id, condition, [anglais], [français], [où on en est, but] */
export const EXPLOITS=[
 ['sang',()=>c('exec')>=1,['First blood','Execute an enemy'],['Premier sang','Exécute un ennemi']],
 ['mur',()=>c('parades')>=60,['The wall','Parry 60 blows'],['Le mur','Pare 60 coups'],()=>[c('parades'),60]],
 ['vent',()=>c('esquives')>=60,['Thin air','60 perfect dodges'],['Du vent','60 esquives parfaites'],()=>[c('esquives'),60]],
 ['intact',()=>c('intact')>=6,['Not a scratch','Clear wave 6 or later without being hit'],['Pas une égratignure','Termine la vague 6, ou une suivante, sans être touché']],
 ['serie',()=>c('serie')>=60,['Sixty','A 60-hit chain'],['Soixante','Une série de 60 coups'],()=>[c('serie'),60]],
 ['colere',()=>c('rang')>=6,['Wrath','Reach the highest style rank'],['Colère','Atteins le plus haut rang de style']],
 ['peur',()=>c('terreur')>=1,['They know your name','Trigger Terror'],['Ils connaissent ton nom','Déclenche la Terreur']],
 ['goliath',()=>c('geants')>=8,['Goliath, again','Bring down 8 giants'],['Goliath, encore','Abats 8 géants'],()=>[c('geants'),8]],
 ['roi',()=>c('champion')>=1,['Dethroned','Defeat the Champion'],['Détrôné','Bats le Champion']],
 ['trois',()=>['brother','kitsune','cuman'].every(n=>D.c['duel_'+n]),['All three','Win a duel against each fighter'],['Les trois','Gagne un duel contre chaque combattant'],()=>[['brother','kitsune','cuman'].filter(n=>D.c['duel_'+n]).length,3]],
 ['tous',()=>['P','k','B','S','M','H','T','V'].every(n=>D.c['duel_'+n]),['Nothing above me','Beat all eight masters in a duel'],['Rien au-dessus','Bats les huit maîtres en duel'],()=>[['P','k','B','S','M','H','T','V'].filter(n=>D.c['duel_'+n]).length,8]],
 ['cour',()=>c('groupes')>=10,['Two birds, three birds','10 group executions'],['D’une pierre trois coups','10 exécutions de groupe'],()=>[c('groupes'),10]],
 ['biblio',()=>Object.values(D.ex).some(L=>L.length>=15),['Repertoire','15 different executions with one fighter'],['Répertoire','15 exécutions différentes avec un même combattant'],()=>[Math.max(0,...Object.values(D.ex).map(L=>L.length)),15]],
 ['mille',()=>c('tues')>=1000,['One man army','Bring down 1,000 enemies'],['Une armée à lui seul','Abats 1 000 ennemis'],()=>[c('tues'),1000]],
 ['coeur',()=>c('coeurs')>=10,['Heartbreaker','Shoot 10 golden hearts in the air'],['Bourreau des cœurs','Tire 10 cœurs d’or en plein vol'],()=>[c('coeurs'),10]],
 ['fil',()=>c('fils')>=12,['Loose ends','Cut 12 red threads'],['Le fil rompu','Tranche 12 fils rouges'],()=>[c('fils'),12]],
 ['retour',()=>c('renvois')>=25,['Return to sender','Send back 25 bullets or blocks'],['Retour à l’envoyeur','Renvoie 25 balles ou blocs'],()=>[c('renvois'),25]],
 ['pot',()=>c('pot')>=1,['Gardening','See a flower pot fall'],['Jardinage','Vois tomber un pot de fleurs']],
 ['statue',()=>c('regards')>=8,['One, two, three','Survive 8 gazes in a row without moving'],['Un, deux, trois','Survis à 8 regards d’affilée sans bouger'],()=>[c('regards'),8]],
 ['deux',()=>c('duo')>=8,['After you','8 executions with your partner'],['Je t’en prie','8 exécutions avec ton partenaire'],()=>[c('duo'),8]],
 ['note',()=>Object.values(D.n).some(n=>n.r>=5),['Top of the class','Finish a chapter with an S'],['Premier de la classe','Termine un chapitre avec un S']],
 ['reflet',()=>c('reflets')>=2,['Bad reflection','Beat both reflections'],['Mauvais reflet','Bats les deux reflets']],
 ['ongle',()=>c('fin')>=1,['Manicure','Finish the campaign'],['Manucure','Termine la campagne']],
 ['p10',()=>c('run')>=10,['Ten waves deep','Reach wave 10 in the Crossing'],['Dix vagues','Atteins la vague 10 dans la Traversée'],()=>[c('run'),10]],
 ['p20',()=>c('run')>=20,['The far shore','Reach wave 20 in the Crossing'],['L’autre rive','Atteins la vague 20 dans la Traversée'],()=>[c('run'),20]],
 ['signe',()=>D.p.length>=12,['Fine print','Sign 12 different pacts'],['Petites lignes','Signe 12 pactes différents'],()=>[D.p.length,12]]];
// ---------------------------------------------------------------- teintes : les rouges changent, le reste suit
const RG=['rouge','rouge_peint','cordon_r','rouge_l','rouge_s','sangle_r','laniere2','galon','crin','cape','cuir_r','lueur'],TON0={};
export const TEINTES=[
 {en:'Original',fr:'Origine',n:0},
 {en:'Ash',fr:'Cendre',n:3,v:'#cfcabd',t:['#ffffff','#a9adb3'],m:{capote:'#7d8187',casque:'#8b8f94',drap:'#4a4e53',gilet:'#2b2e32',plaque:'#6d7177',caftan:'#4a4c50',laque_n:'#26282b'}},
 {en:'Cobalt',fr:'Cobalt',n:6,v:'#2450d8',t:['#ffffff','#2f6bff'],m:{capote:'#1d3684',casque:'#2a4496',plaque:'#253f8c',drap:'#1c2233',laniere:'#c89a3a',echarpe:'#e8e4da',caftan:'#e2e0d8'}},
 {en:'Verdigris',fr:'Vert-de-gris',n:10,v:'#1f9a72',t:['#ffffff','#22c08a'],m:{capote:'#1f5040',casque:'#3a7a64',plaque:'#2f6452',drap:'#232a22',gilet:'#1b211c',caftan:'#2b2a22',echarpe:'#d8c9a0'}},
 {en:'Mourning',fr:'Deuil',n:14,v:'#1c1d21',t:['#ffffff','#3a3c44'],m:{blanc:'#2a2b30',blanc_s:'#303138',porcelaine:'#ece8df',capote:'#e6e1d5',casque:'#dcd7cb',plaque:'#cfcabe',caftan:'#e2ddd0',cheveux:'#17181b',lueur:'#ffffff'}},
 {en:'Gold seams',fr:'Coutures d’or',n:19,v:'#d99a1e',t:['#fffbe8','#ffb52e'],m:{acier:'#8a6a24',lamelle:'#9a7626',lame:'#e8c060',casque:'#17150f',plaque:'#b08428',capote:'#241b0f',caftan:'#1b1813',blanc:'#f2ead2'}}];
/** Applique la teinte choisie aux matières d'un modèle (elles sont partagées par tous ses clones). */
export function teindre(nom,{x,brut},TON){const t=TEINTES[D.t[nom]||0]||TEINTES[0];TON0[nom]??=[...TON[nom]];const w=t.t||TON0[nom];TON[nom][0]=w[0];TON[nom][1]=w[1];const vu=new Set();x.traverse(o=>{const m=o.isMesh&&o.material;if(!m||!m.color||vu.has(m))return;vu.add(m);m.userData.c0??=m.color.clone();const n=brut[o.name]?.name,q=t.m?.[n]||(t.v&&RG.includes(n)?t.v:null);if(m.emissive){m.userData.e0??=m.emissiveIntensity;m.emissiveIntensity=q?m.userData.e0*.1:m.userData.e0}if(!q){m.color.copy(m.userData.c0);return}const z=m.userData.c0,b=Math.max(z.r,z.g,z.b);m.color.set(q);if(n=='lueur'){const k=Math.max(m.color.r,m.color.g,m.color.b)||1;m.color.multiplyScalar(Math.max(b,.5)/k*(t.m?.lueur?.8:1.1))}})}
const nbF=()=>EXPLOITS.filter(e=>D.f[e[0]]).length;
const FILE=[];let montre=false;
const suivant=()=>{/* jamais pendant une scène */if(FILE.length&&document.body.classList.contains('cine')){montre=true;setTimeout(suivant,800);return}const q=FILE.shift(),n=$('toast');if(!q){montre=false;return}montre=true;n.innerHTML=`<i>${q[0]}</i><b></b><span></span>`;n.children[1].textContent=q[1];n.children[2].textContent=q[2]||'';n.className='on';setTimeout(()=>{n.className='';setTimeout(suivant,350)},q[3]||3600)};
export const progres={get d(){return D},vaincu:n=>(D.c['duel_'+n]||0)>0,
 plus(k,n=1){D.c[k]=c(k)+n;sale=true},max(k,n){if(n>c(k)){D.c[k]=n;sale=true}},
 exec(n,t){const L=D.ex[n]??=[];if(!L.includes(t))L.push(t);progres.plus('exec')},pacte(id){if(!D.p.includes(id)){D.p.push(id);sale=true}},
 verifier(){if(!sale)return;sale=false;const a=nbF();for(const e of EXPLOITS)if(!D.f[e[0]]&&e[1]()){D.f[e[0]]=Date.now();const q=tr(e[2],e[3]);progres.toast('★',q[0],q[1])}const b=nbF();for(const t of TEINTES)if(t.n>a&&t.n<=b)progres.toast('◆',tr('New colours: ','Nouvelles couleurs : ')+tr(t.en,t.fr),tr('Choose them with your fighter','À choisir avec ton combattant'));garder()},
 toast(i,a,b,d){FILE.push([i,a,b,d]);if(!montre)suivant()},
 /** Note de chapitre : rend vrai si elle est meilleure que l'ancienne. */
 noter(ch,r,t){const o=D.n[ch],m=!o||r>o.r||r==o.r&&t<o.t;if(m)D.n[ch]={r,t:Math.round(t)};sale=true;garder();return m},
 note:ch=>D.n[ch]?LET[D.n[ch].r]:'',
 /** Une traversée finie : rend sa place parmi les cinq meilleures de ce combattant (0 : la meilleure). */
 classer(n,o){const L=D.run[n]??=[];L.push(o);L.sort((a,b)=>b.s-a.s);L.length=Math.min(5,L.length);progres.max('run',o.v);garder();return L.indexOf(o)},
 meilleure:n=>D.run[n]?.[0],
 teinte:n=>D.t[n]||0,choisirTeinte(n,i){D.t[n]=i;garder()},ouverte:i=>nbF()>=TEINTES[i].n,LET,
 // ---------------------------------------------------------------- écrans
 page(){const n=$('exploits'),k=nbF();n.innerHTML=`<header><h1>${tr('Feats','Exploits')}</h1><p>${k} / ${EXPLOITS.length}</p><button id="exr">${tr('Back','Retour')}</button></header><div class="g">${EXPLOITS.map(e=>{const q=tr(e[2],e[3]),ok=D.f[e[0]],a=e[4]?.();return`<div class="${ok?'ok':''}"><b>${q[0]}</b><span>${q[1]}</span>${a&&!ok?`<i><u style="transform:scaleX(${Math.min(1,a[0]/a[1])})"></u></i><em>${Math.min(a[0],a[1])} / ${a[1]}</em>`:''}</div>`}).join('')}</div><footer>${TEINTES.slice(1).map(t=>`<span class="${k>=t.n?'ok':''}"><s style="background:${t.v}"></s>${tr(t.en,t.fr)} ${k>=t.n?'':`<em>${t.n}</em>`}</span>`).join('')}</footer>`;n.hidden=false;$('exr').onclick=()=>n.hidden=true;$('exr').focus()},
 pastilles(n){return TEINTES.map((t,i)=>nbF()>=t.n?`<u data-t="${i}" class="${(D.t[n]||0)==i?'on':''}" title="${tr(t.en,t.fr)}" style="background:${t.v||'#b3222a'}"></u>`:'').join('')}};
const temps=s=>`${s/60|0}:${String(Math.round(s%60)).padStart(2,'0')}`;
/** Ajoute à ui le rang de style, le choix des pactes et le bilan. ctl : bloquer() met en pause, rendre() reprend. */
export function panneaux(ui,ctl){let mot='',rA=-1;
 ui.rang=(r,k)=>{const e=$('rang');if(e.hidden!=!r)e.hidden=!r;if(!r){rA=0;return}if(r!=rA){e.className='r'+r+(r>rA?' haut':'');void e.offsetWidth;rA=r;e.children[0].textContent=LET[r];e.children[1].textContent=MOTS[langue()][r]}e.lastChild.firstChild.style.transform=`scaleX(${k})`};
 ui.pactes=(L,pris,PACTES,cb)=>{ctl.bloquer();const n=$('pactes');n.innerHTML=`<h2>${tr('Sign one','Signe-en un')}</h2><div class="g">${L.map((q,i)=>{const t=tr(q.en,q.fr);return`<button data-i="${i}"><i>${i+1}</i><b>${t[0]}</b><span class="d">${t[1]}</span><span class="x">${t[2]}</span></button>`}).join('')}</div><p>${pris.map(id=>{const q=PACTES.find(q=>q.id==id);return`<s>${tr(q.en,q.fr)[0]}</s>`}).join('')}</p>`;n.hidden=false;const t0=performance.now(),fini=i=>{if(!L[i]||performance.now()-t0<350)return;removeEventListener('keydown',cle);n.hidden=true;cb(L[i]);ctl.rendre()},cle=e=>{const i={Digit1:0,Digit2:1,Digit3:2,Numpad1:0,Numpad2:1,Numpad3:2}[e.code];if(i!==undefined)fini(i)};addEventListener('keydown',cle);n.querySelector('.g').onclick=e=>{const b=e.target.closest('button');if(b)fini(+b.dataset.i)};n.querySelector('button').focus()};
 /** o : {titre, sous, note, lignes:[[nom, valeur]], pied, encore(), quitter()} */
 ui.bilan=o=>{ctl.bloquer();const n=$('bilan');n.innerHTML=`<div><h2>${o.titre}</h2><p>${o.sous||''}</p><div class="n"><b class="r${o.note}">${LET[o.note]}</b><dl>${o.lignes.map(l=>`<dt>${l[0]}</dt><dd>${l[1]}</dd>`).join('')}</dl></div>${o.pied?`<p class="pi">${o.pied}</p>`:''}<div class="l"><button class="v">${o.oui}</button><button>${o.non}</button></div></div>`;n.hidden=false;const[a,b]=n.querySelectorAll('.l button');a.onclick=()=>{n.hidden=true;o.encore()};b.onclick=()=>{n.hidden=true;o.quitter()};a.focus()};
 ui.temps=temps;ui.tr=tr}
