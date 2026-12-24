from essai import *
# ar.py perso genre [i…] : planche d'une chorégraphie par ligne ; et mesures de contact
n,genre=sys.argv[1],sys.argv[2];ids=[int(x) for x in sys.argv[3:]]
JS='''async([n,genre])=>{const A=await import('/jeu/src/arts.js'),C=await import('/jeu/src/corps.js'),T=await import('three');window.AR=A.ARTS[n][genre];window.LI=C.lire;const V=(x,y,z)=>new T.Vector3(x,y,z);
 for(const q of G.EN){q.vivant=false;q.g.visible=false}const e=G.EN[1];e.naitre(0,0,false);e.ech=1;e.g.scale.setScalar(1);e.scene=1;e.g.visible=true;const h=G.heros;window.CL=null;
 const seg=(p,a,b)=>{const d=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(d)/d.lengthSq()));return p.distanceTo(a.clone().addScaledVector(d,t))},ss=(a,b,c,d)=>{let m=9;for(let i=0;i<=12;i++)m=Math.min(m,seg(a.clone().lerp(b,i/12),c,d));return m};
 window.aller=(i,t)=>{const c=AR[i];if(CL!=c||t<h._t){CL=c;h._t=0;h.der=null;h.M0=null;h.corps.sol={L:{s:0,r:0},R:{s:0,r:0}};h.corps.ar={L:{},R:{}};h.fk=1;e.fk=1;e.der=null;pose(0,0)}const N=Math.max(1,Math.round((t-h._t)/.00833)),t0=h._t;for(let k=1;k<=N;k++)pose(t0+(t-t0)*k/N,(t-t0)/N);h._t=t};
 const pose=(t,dt)=>{const c=CL,q=LI(c,Math.min(t,c.dur-.001)),v=LI(c.V,Math.min(t,c.dur-.001)),U=h.corps.U,m=U/e.U;h.pos.set(0,0,-12);h.cap=0;h.piv.rotation.x=0;h.piv.position.y=h.hh;h.afficher(q,dt);for(const f of['pl','pr'])v[f]=[v[f][0]*m,v[f][1],v[f][2]*m,...v[f].slice(3)];v.w=[v.w[0]*m,v.w[1]*m,v.w[2]];e.pos.set(0,0,-12);e.cap=0;e.afficher(v,dt)};
 window.contact=()=>{const o=k=>e.os(k),l=h.lame(),tr=[o('root'),o('spine01')],te=[o('neck01'),o('head').add(V(0,.1,0))],r={};const J=[];for(const x of['L','R'])J.push([o('upperleg01_'+x),o('lowerleg01_'+x),.08],[o('lowerleg01_'+x),o('foot_'+x),.06]);const f=(a,b)=>+(Math.min(ss(a,b,...tr)-.13,ss(a,b,...te)-.09,...J.map(j=>ss(a,b,j[0],j[1])-j[2]))).toFixed(2);r.lame=f(l[0],l[1]);for(const x of['L','R']){const p=h.os('foot_'+x);r['pied'+x]=f(p,p.clone().add(V(0,.04,.05)));const w=h.os('wrist_'+x);r['main'+x]=f(w,w.clone().add(V(0,0,.08)))}r.tete=f(h.os('head'),h.os('head').add(V(0,.1,.08)));r.genou=f(h.os('lowerleg01_R'),h.os('lowerleg01_R').add(V(0,.01,.05)));r.ep=f(h.os('upperarm01_L'),h.os('upperarm01_L').add(V(0,0,.05)));const B=(a,b)=>Math.min(...['L','R'].flatMap(x=>{const E=o('lowerarm01_'+x),W=o('wrist_'+x),A=o('upperarm01_'+x);return[ss(a,b,A,E)-.07,ss(a,b,E,W)-.05]}));r.bras={lame:B(l[0],l[1]),mainL:B(h.os('wrist_L'),h.os('wrist_L').add(V(0,0,.05))),mainR:B(h.os('wrist_R'),h.os('wrist_R').add(V(0,0,.05))),piedR:B(h.os('foot_R'),h.os('foot_R').add(V(0,.02,.04)))};const c=h.canon();r.tir=f(c.p,c.p.clone().addScaledVector(c.d,3));
  const M=h.corps.mes||{};r.flex=Math.round(Math.max(...Object.values(M).map(m=>Math.abs(m.flex||0))));return r};
 return AR.map(c=>({titre:c.titre,dur:c.dur,brise:c.brise,ev:c.ev.map(e=>[e[0],e[1],e[2]]),seg:c.orig?null:c.seg}))}'''
with sync_playwright() as p:
    g=ouvrir(p,n,330,330);g.evaluate('document.getElementById("hud").hidden=true');L=g.evaluate(JS,[n,genre]);print(g.err)
    g.evaluate('''()=>{window.voir=()=>{const c=G.cam,h=G.heros.os('root'),e=G.EN[1].os('root'),x=(h.x+e.x)/2,z=(h.z+e.z)/2;c.position.set(x-2.6,1.55,z-1.35);c.lookAt(x,.92,z+.1)}}''')
    R=[];COL=14
    for i,c in enumerate(L):
        if ids and i not in ids:continue
        H=[e for e in c['ev'] if e[1] in('coup','gros','tir','parade','trait')];fin=(c['brise'] or c['dur']-.35);print(f"{i} {c['titre']} durée {fin:.2f}",end=' : ')
        T=[]
        for a,e in enumerate(H):T+= [max(0,e[0]-.07),e[0]+.004,e[0]+.07]
        T=sorted({round(t,3) for t in T if t<fin+.1})
        if len(T)>COL:T=[T[round(k*(len(T)-1)/(COL-1))] for k in range(COL)]
        hs={round(e[0]+.004,3):e for e in H};al=sorted(set(T)|set(hs))
        for t in al:
            g.evaluate('([i,t])=>aller(i,t)',[i,t])
            if t in hs:
                m=g.evaluate('contact()');k=min(('lame','piedL','piedR','mainL','mainR','tete','genou','ep','tir'),key=lambda k:m[k]);print(f"{hs[t][1][0]}{(hs[t][2] or '--')[:2]} {k}{m[k]:+.2f} l{m['lame']:+.2f} f{m['flex']}",end=' | ')
            if t in T:g.evaluate('voir()');R.append(vue(g,f"{i} {t:.2f} {'X' if t in hs else ''}"))
        while len(R)%COL:R.append(Image.new('RGB',(330,330)))
        print()
    planche(R,COL,f'out/ar_{n}_{genre}.jpg');im=Image.open(f'out/ar_{n}_{genre}.jpg');im.resize((im.width*45//100,im.height*45//100)).save(f'out/ar_{n}_{genre}.jpg',quality=88)
