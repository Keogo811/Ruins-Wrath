# rv.py moi contre|- secondes pas interface [vague] : combat joué par le robot, puis aperçu du montage rejoué en 3D → out/rv_<moi>_NN.jpg
from essai import *
import base64,io
a,b,sec,pas,ui=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]=='1';vg=int(sys.argv[6]) if len(sys.argv)>6 else 9
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate
    print(E('''async([a,b,v])=>{G.difficulte('normale');if(b=='-'){await G.choisir(a);G.vagueA(v)}else{G.decor('lycoris');await G.choisir(a,b)}const ok=await G.enr.preparer(true);G.enr.H=540;G.enr.W=960;window.duel=b!='-';return[ok,G.enr.cfg?.codec]}''',[a,b,vg]))
    E('''()=>{window.CO=[0,0,0];window.bot=()=>{const h=G.heros,R=duel?G.troupe.x[0]:G.EN.filter(q=>q.vivant&&!q.absente).sort((x,y)=>x.pos.distanceTo(h.pos)-y.pos.distanceTo(h.pos))[0];if(h.pv<30)h.pv=100;if(!h.vivant||!R||!R.vivant)return;const f=G.J.faible?.(h.pos);const D=h.pos.distanceTo(R.pos);G.J.camCap=Math.atan2(R.pos.x-h.pos.x,R.pos.z-h.pos.z);G.e.bas.clear();if(D>3)G.e.bas.add('KeyW');const x=Math.random();if(f&&x<.2)cmd('special');else if(R.menace!==null&&R.menace<.2&&x<.5)cmd('coup');else if(D<3&&x<.12)cmd('coup');else if(h.fureur>40&&D<5&&x<.02)cmd('special');else if(x<.02)cmd('balle')};
      window.tour=n=>{for(let i=0;i<n;i++){bot();for(let k=0;k<2;k++)G.pas(1/60);G.J.monde;G.m.s.updateMatrixWorld();const t=performance.now();G.enr.image(G.J.temps);const d=performance.now()-t;CO[0]+=d;CO[1]++;CO[2]=Math.max(CO[2],d)}}}''')
    for _ in range(int(sec)):E('tour(30)')
    print(E("G.enr.M.map(m=>m.type+' '+m.s.toFixed(1)+' '+m.a.toFixed(1)+'-'+(m.ouvert?'…':m.b.toFixed(1)))"))
    print('capture ms moy/max',E("[CO[0]/CO[1],CO[2]]"),E("(()=>{const B=G.enr.bande;let o=0;const vu=new Set;for(const f of B.F){o+=f.mf.byteLength+f.mi.byteLength;for(const L of[f.I,f.g,f.M])for(let i=1;i<L.length;i+=2){const s=L[i];if(vu.has(s))continue;vu.add(s);if(s.byteLength)o+=s.byteLength;else for(const k in s)o+=s[k]?.byteLength||0}}return['images',B.F.length,'objets',B.R.length,'Mo',(o/1e6).toFixed(1),'ko/image',(o/1e3/B.F.length).toFixed(1)]})()"))
    print(E('''()=>{const B=G.enr.bande,vu=new Set,T={};const nom=i=>{const o=B.R[i].o;return (o.name||o.type)+'/'+(o.parent?.name||o.parent?.type)+(o.isInstancedMesh?o.instanceMatrix.count:'')+'#'+o.geometry?.attributes.position.count};for(const f of B.F){for(let i=0;i<f.I.length;i+=2){const s=f.I[i+1];if(vu.has(s))continue;vu.add(s);T['I '+nom(f.I[i])]=(T['I '+nom(f.I[i])]||0)+s.f.byteLength+(s.co?.byteLength||0)}for(let i=0;i<f.g.length;i+=2){const s=f.g[i+1];for(const k in s){if(vu.has(s[k]))continue;vu.add(s[k]);const q='g '+k+' '+nom(f.g[i]);T[q]=(T[q]||0)+s[k].byteLength}}for(let i=0;i<f.M.length;i+=2){const s=f.M[i+1];if(vu.has(s))continue;vu.add(s);T.M=(T.M||0)+s.byteLength}T.mat=(T.mat||0)+f.mf.byteLength}return Object.entries(T).sort((a,b)=>b[1]-a[1]).slice(0,14).map(([k,v])=>k+' '+(v/1e3/B.F.length).toFixed(1)).join('\\n')}'''))
    r=E('''async([pas,ui])=>{window.VG=[];const r=await G.enr.monter({interface:ui,essai:{pas,f:(c,t)=>{const d=new OffscreenCanvas(640,360),x=d.getContext('2d');x.drawImage(c,0,0,640,360);x.fillStyle='#ff0';x.font='13px sans-serif';x.fillText(t,8,14);VG.push(d.convertToBlob({type:'image/jpeg',quality:.86}).then(b=>b.arrayBuffer()).then(b=>{const u=new Uint8Array(b);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return btoa(s)}))}}});return r}''',[pas,ui]);print(r)
    if pas>900:raise SystemExit
    L=E('Promise.all(VG)');from PIL import Image
    im=[Image.open(io.BytesIO(base64.b64decode(x))) for x in L];n=20
    for k in range(0,len(im),n):
        q=im[k:k+n];P=Image.new('RGB',(640*4,360*((len(q)+3)//4)));[P.paste(x,((i%4)*640,i//4*360)) for i,x in enumerate(q)];P.save(f'out/rv_{a}_{k//n:02d}.jpg',quality=88)
    print(len(im),g.err)
