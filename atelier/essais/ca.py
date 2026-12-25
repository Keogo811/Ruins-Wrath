# ca.py quoi clip[,clip…] [n images] [angle] : un geste seul, de près, sans combat. quoi = champion | brother | kitsune | cuman
from essai import *
qui,clips=sys.argv[1],sys.argv[2].split(',');n=int(sys.argv[3]) if len(sys.argv)>3 else 12;ang=float(sys.argv[4]) if len(sys.argv)>4 else 62
with sync_playwright() as p:
    g=ouvrir(p,'brother' if qui=='champion' else qui,520,440);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}')
    E('''async([qui,a])=>{const C=await import('/jeu/src/corps.js'),M=await import('/jeu/src/poses.js'),P=await import('/jeu/src/mouvements.js'),Tt=await import('three');G.decor('rempart');let B={},K;
     if(qui=='champion'){G.lever&&await G.lever();K=G.troupe.k[0];B=(await import('/jeu/src/champion-gestes.js')).G;for(const q of G.EN){q.vivant=false;q.g.visible=false}G.heros.g.visible=false;G.heros.tr.a.visible=G.heros.tr.b.visible=false;K.J=G.J;K.naitre(0,0);K.vivant=true;K.g.visible=true}
     else{K=G.heros;for(const q of G.EN){q.vivant=false;q.g.visible=false}B={...(await import('/jeu/src/imparables.js')).ROUGES[qui],assaut:(await import('/jeu/src/assaut.js')).ASSAUT[qui]};try{((await import('/jeu/src/amples.js')).AMPLES[qui]||[]).forEach((c,i)=>B['a'+i]=c)}catch(e){console.error(e.message)}try{Object.assign(B,(await import('/jeu/src/defaites.js')).DEFAITES[qui])}catch(e){console.error(e.message)}try{Object.assign(B,(await import('/jeu/src/scenes.js')).PIECES[qui])}catch(e){}try{Object.assign(B,(await import('/jeu/src/attitudes.js')).ATTITUDES[qui])}catch(e){}}
     window.debut=(n,z)=>{const c=B[n];window.C0=c;window.tt=0;K.pos.set(0,0,-6);K.cap=0;K.g.rotation.y=0;if(K.piv){K.piv.rotation.set(0,0,0);K.piv.position.y=K.hh;K.M0=null}K.etat='frappe';K.clip={touche:c.touche};if(K.tr){K.tr.h.length=0}K.de=null;K.fk=1;for(let i=0;i<30;i++)K.afficher(C.locale?C.locale(C.lire(c,0)).p:C.lire(c,0),.03);return c.dur};
     window.pas_=(d)=>{const N=Math.max(1,Math.round(d*60));for(let i=0;i<N;i++){tt+=d/N;const l=(C.locale||M.locale)(C.lire(C0,Math.min(tt,C0.dur-.001)));K.pos.set(l.x*K.U||0,0,l.z*K.U-6);K.t=tt;K.afficher(l.p,d/N);if(K.nom&&K.tr&&qui!='champion')K.tr.maj(K.lame(),tt>C0.touche-.2&&tt<C0.touche+.2,d/N);G.J.fx.maj?.(d/N)}
      const H=qui=='champion'?1.75:1.15,A=a*Math.PI/180,R=qui=='champion'?7.6:5,c=G.cam;c.fov=38;c.updateProjectionMatrix();c.position.set(K.pos.x+Math.sin(A)*R,H+.7,K.pos.z+Math.cos(A)*R);c.lookAt(K.pos.x,H-.15,K.pos.z+.3);const U=G.m.U;U.rouge.value=U.vite.value=U.froid.value=0;U.encre.value=0;U.shk.value.set(0,0);G.m.caches.length=0;G.m.rendre(new Tt.Vector3(K.pos.x,0,K.pos.z),G.J.fx.groupe);return tt.toFixed(2)}}''',[qui,ang])
    for c in clips:
        d=E('c=>debut(c)',c);R=[];tch=E('C0.touche');fin=(min(d,E('C0.ev?.length?C0.ev.at(-1)[0]:C0.touche')+.4)) if tch<9 else d
        T=[fin*i/(n-1) for i in range(n)] if tch>=9 or n<9 or clips[0][0]=='a' and len(clips[0])==2 else sorted([tch*.92*i/(n*.55-1) for i in range(int(n*.55))]+[tch,tch+.05]+[tch+.05+(fin-tch-.05)*(i+1)/(n-int(n*.55)-2) for i in range(n-int(n*.55)-2)])
        t0=0
        for t in T:
            tx=E('d=>pas_(d)',max(.001,t-t0));t0=t;q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85)));ImageDraw.Draw(q).text((8,6),f'{c} {tx}'+(' IMPACT' if abs(t-tch)<.001 else ''),fill='yellow');R.append(q)
        planche(R,6,f'out/ca_{c}.jpg')
    print(g.err)
