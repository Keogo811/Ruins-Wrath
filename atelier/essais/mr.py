# mr.py : le montage quand un mur sépare la caméra du duel → out/mr.jpg (avant l'effacement forcé à gauche, après à droite)
from essai import *
import base64,io
with sync_playwright() as p:
    g=ouvrir(p,'brother',960,540);E=g.evaluate
    print(E('''async()=>{G.difficulte('normale');G.decor('lycoris');await G.choisir('brother','kitsune');await G.enr.preparer(true);G.enr.H=540;G.enr.W=960;const h=G.heros,R=G.troupe.x[0];let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();const w=G.J.monde.murs[0];return [w.x0,w.x1,w.z0,w.z1,w.h]}'''))
    E('''()=>{const h=G.heros,R=G.troupe.x[0];for(let i=0;i<200;i++){h.pv=100;h.inv=9;const w=G.J.monde.murs[0],s=Math.sign(-(w.x0+w.x1));h.pos.x=(s>0?w.x1:w.x0)+s*1.3;h.pos.z=(w.z0+w.z1)/2-1;R.pos.x=h.pos.x;R.pos.z=h.pos.z+1.8;if(i%20==5)cmd('coup');G.pas(1/60);G.pas(1/60);G.m.s.updateMatrixWorld();G.enr.image(G.J.temps);if(i==60||i==130)G.enr.fort('special',6,1,1.4)}}''')
    r=E('''async()=>{window.VG=[];const M=await import('/jeu/src/realisateur.js'),P=M.Realisateur.prototype,anc=P.choisir;P.choisir=function(i0,i1,dt,mo,o){const m=anc.call(this,i0,i1,dt,mo,o),w=G.J.monde.murs[0],s=Math.sign(-(w.x0+w.x1));m.C=m.C.map((c,k)=>{const a=m.S.A[k];return c.clone().set((w.x0+w.x1)/2-s*2.2,a.y+1.2,a.z+.8)});m.R=m.C.map((c,k)=>m.S.A[k].clone().setY(1.1));m.f=[50,50];return m};const r=await G.enr.monter({essai:{pas:20,f:(c,t)=>{const d=new OffscreenCanvas(640,360);d.getContext('2d').drawImage(c,0,0,640,360);VG.push(d.convertToBlob({type:'image/jpeg',quality:.86}).then(b=>b.arrayBuffer()).then(b=>{const u=new Uint8Array(b);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}))}}});return r}''');print(r)
    from PIL import Image
    L=[Image.open(io.BytesIO(base64.b64decode(x))) for x in E('Promise.all(VG)')][:8];P=Image.new('RGB',(2560,720));[P.paste(x,((i%4)*640,i//4*360)) for i,x in enumerate(L)];P.save('out/mr.jpg',quality=88);print(g.err)
