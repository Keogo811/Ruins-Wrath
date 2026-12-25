import fs from'fs';import{MeshoptSimplifier as S}from'/home/claude/perso/opt/node_modules/meshoptimizer/index.js';await S.ready;
const b=JSON.parse(fs.readFileSync('/home/claude/perso/foule/brut.json')),F=s=>{const u=Buffer.from(s,'base64');return new Float32Array(u.buffer.slice(u.byteOffset,u.byteOffset+u.length))},I=s=>{const u=Buffer.from(s,'base64');return new Uint32Array(u.buffer.slice(u.byteOffset,u.byteOffset+u.length))};
let ix=I(b.ix);const N=Object.keys(b.R),P=N.map(n=>F(b.R[n].p)),nv=P[0].length/3,ref=[P[N.indexOf('guet')],P[N.indexOf('f2')],P[N.indexOf('long')]];
const re=I(JSON.parse(fs.readFileSync('/home/claude/perso/foule/soude.json'))),m={size:new Set(re).size};
ix=ix.map(i=>re[i]);const L=[];for(let i=0;i<ix.length;i+=3)if(ix[i]!=ix[i+1]&&ix[i+1]!=ix[i+2]&&ix[i]!=ix[i+2])L.push(ix[i],ix[i+1],ix[i+2]);
const red=(cible)=>{const[r,e]=S.simplify(new Uint32Array(L),ref[0],3,cible*3,1,['Permissive']);const u=[...new Set(r)].sort((a,b)=>a-b),q=new Map(u.map((x,i)=>[x,i]));return{u,i:[...r].map(x=>q.get(x)),e}};
const A=red(+process.argv[2]||1500);console.log('sommets',nv,m.size,'triangles',L.length/3,'->',A.i.length/3,A.u.length,'erreur',A.e);
const E=2.4,o={e:E,n:A.u.length,i:Buffer.from(new Uint16Array(A.i).buffer).toString('base64'),p:{}};for(const[k,n]of N.entries()){const q=new Int16Array(A.u.length*3);A.u.forEach((v,i)=>{for(let j=0;j<3;j++)q[i*3+j]=Math.round(Math.max(-1,Math.min(1,P[k][v*3+j]/E))*32767)});const r=x=>x.map(v=>+v.toFixed(4));o.p[n]={p:Buffer.from(q.buffer).toString('base64'),t:r(b.R[n].t),g:r(b.R[n].g),d:r(b.R[n].d),v:r(b.R[n].v)}}
fs.writeFileSync('/home/claude/perso/jeu/modeles/foule.json',JSON.stringify(o));console.log(fs.statSync('/home/claude/perso/jeu/modeles/foule.json').size/1024|0,'Ko')
