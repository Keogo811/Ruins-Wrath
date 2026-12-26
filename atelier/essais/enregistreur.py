# en.py moi contre|- secondes 0 interface [vague] : combat joué par le robot, monté en mp4 par le jeu → out/montage_<moi>.mp4
from essai import *
import base64,io,time
a,b,sec,pas,ui=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]=='1';vg=int(sys.argv[6]) if len(sys.argv)>6 else 9
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate
    print(E("import('/jeu/src/sons.js').then(async s=>{await s.reveiller();return s.etat().c})"))
    print(E('''async([a,b,v])=>{G.difficulte('normale');if(b=='-'){await G.choisir(a);G.vagueA(v)}else{G.decor('lycoris');await G.choisir(a,b)}const ok=await G.enr.preparer(true);G.enr.H=540;G.enr.W=960;window.duel=b!='-';return[ok,G.enr.cfg?.codec]}''',[a,b,vg]))
    E('''()=>{window.CO=[0,0,0];window.bot=()=>{const h=G.heros,R=duel?G.troupe.x[0]:G.EN.filter(q=>q.vivant&&!q.absente).sort((x,y)=>x.pos.distanceTo(h.pos)-y.pos.distanceTo(h.pos))[0];if(h.pv<30)h.pv=100;if(!h.vivant||!R||!R.vivant)return;const f=G.J.faible?.(h.pos);const D=h.pos.distanceTo(R.pos);G.J.camCap=Math.atan2(R.pos.x-h.pos.x,R.pos.z-h.pos.z);G.e.bas.clear();if(D>3)G.e.bas.add('KeyW');const x=Math.random();if(f&&x<.2)cmd('special');else if(R.menace!==null&&R.menace<.2&&x<.5)cmd('coup');else if(D<3&&x<.12)cmd('coup');else if(h.fureur>40&&D<5&&x<.02)cmd('special');else if(x<.02)cmd('balle')};
      window.tour=n=>{for(let i=0;i<n;i++){bot();for(let k=0;k<2;k++)G.pas(1/60);G.J.monde;G.m.s.updateMatrixWorld();const t=performance.now();G.enr.image(G.J.temps);const d=performance.now()-t;CO[0]+=d;CO[1]++;CO[2]=Math.max(CO[2],d)}}}''')
    for _ in range(int(sec)):E('tour(30)')
    print(E("G.enr.M.map(m=>m.type+' '+m.s.toFixed(1)+' '+m.a.toFixed(1)+'-'+(m.ouvert?'…':m.b.toFixed(1)))"))
    print('capture ms moy/max',E("[CO[0]/CO[1],CO[2]]"),E("(()=>{const B=G.enr.bande;let o=0;const vu=new Set;for(const f of B.F){o+=f.mf.byteLength+f.mi.byteLength;for(const L of[f.I,f.g,f.M])for(let i=1;i<L.length;i+=2){const s=L[i];if(vu.has(s))continue;vu.add(s);if(s.byteLength)o+=s.byteLength;else for(const k in s)o+=s[k]?.byteLength||0}}return['images',B.F.length,'objets',B.R.length,'Mo',(o/1e6).toFixed(1),'ko/image',(o/1e3/B.F.length).toFixed(1)]})()"))
    t=time.time();r=E('''async ui=>{const f=await G.enr.monter({interface:ui});window.FF=f;return{d:f.duree,plans:f.plans,w:f.w,h:f.h,codec:f.codec,son:f.son,Mo:f.blob.size/1e6}}''',ui);print(r,round(time.time()-t),'s')
    d=E('''async()=>{const b=new Uint8Array(await FF.blob.arrayBuffer());let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));return btoa(s)}''');open(f'out/montage_{a}.mp4','wb').write(base64.b64decode(d))
    # le jeu reprend-il exactement comme avant ?
    E("()=>{G.rendre()}");g.screenshot(path=f'out/apres_{a}.png');E("tour(20)");E("G.rendre()");g.screenshot(path=f'out/apres2_{a}.png');print(E("[G.heros.etat,G.heros.pv,G.J.sc.en?.type]"),g.err)
