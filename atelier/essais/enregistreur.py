# en.py moi contre secondes : un vrai duel joué par le robot, filmé par l'enregistreur du jeu, puis monté en mp4 → out/montage_<moi>.mp4
from essai import *
import base64
a,b=sys.argv[1:3];sec=float(sys.argv[3]) if len(sys.argv)>3 else 40;W,H=(960,540)
with sync_playwright() as p:
    g=ouvrir(p,a,W,H);E=g.evaluate
    print(E("import('/jeu/src/sons.js').then(async s=>{await s.reveiller();return s.etat().c})"))
    print(E('''async([a,b])=>{G.difficulte('normale');G.decor('lycoris');await G.choisir(a,b);const ok=await G.enr.preparer(false);return[ok,G.enr.cfg?.codec,G.enr.cfg?.hardwareAcceleration,G.enr.W]}''',[a,b]))
    E('''()=>{let s=7;window.bot=()=>{const h=G.heros,R=G.troupe.x[0];if(!R||h.pv<30)h.pv=100;if(!h.vivant||!R.vivant)return;const f=G.J.faible?.(h.pos);const D=h.pos.distanceTo(R.pos);G.J.camCap=Math.atan2(R.pos.x-h.pos.x,R.pos.z-h.pos.z);const x=Math.random();if(f&&x<.2)cmd('special');else if(R.menace!==null&&R.menace<.2&&x<.5)cmd('garde');else if(D<3&&x<.12)cmd('coup');else if(h.fureur>40&&D<5&&x<.02)cmd('special');else if(x<.02)cmd('balle')}}''')
    n=int(sec*30)
    PAS='''async n=>{for(let i=0;i<n;i++){bot();G.pas(1/60);G.pas(1/60);G.rendre();while(G.enr.enc?.encodeQueueSize>2)await new Promise(r=>setTimeout(r,3))}}'''
    if len(sys.argv)>4:
        E(PAS,120);E("()=>{const h=G.heros;h.etat='libre';h.act=null;G.J.sc.lancer('eclair',G.troupe.x[0])}");E(PAS,150);E("()=>{const h=G.heros;h.etat='libre';h.act=null;G.J.sc.lancer('melee',G.troupe.x[0],{bombe:true,n:3,premier:G.heros.nom=='cuman'?0:1})}");E(PAS,180);n=150
    E('''async n=>{for(let i=0;i<n;i++){bot();G.pas(1/60);G.pas(1/60);G.rendre();if(i%6==0)await new Promise(r=>setTimeout(r,0));while(G.enr.enc?.encodeQueueSize>2)await new Promise(r=>setTimeout(r,3))}}''',n) if n<200 else [E('''async n=>{for(let i=0;i<n;i++){bot();G.pas(1/60);G.pas(1/60);G.rendre();while(G.enr.enc?.encodeQueueSize>2)await new Promise(r=>setTimeout(r,3))}}''',150) for _ in range(n//150)]
    print(E("G.enr.M.map(m=>m.type+' '+m.s.toFixed(1)+' '+m.a.toFixed(1)+'-'+(m.ouvert?'…':m.b.toFixed(1)))"),E("[G.enr.C.length,G.enr.S.length,G.enr.perdu,G.enr.passe?.M.length]"))
    r=E('''async()=>{const t=performance.now(),f=await G.enr.monter({});window.FF=f;return{d:f.duree,plans:f.plans,w:f.w,h:f.h,codec:f.codec,son:f.son,Mo:f.blob.size/1e6,ms:performance.now()-t}}''');print(r)
    d=E('''async()=>{const b=new Uint8Array(await FF.blob.arrayBuffer());let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));return btoa(s)}''');open(f'out/montage_{a}.mp4','wb').write(base64.b64decode(d));print(g.err)
