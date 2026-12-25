# cb.py qui clip t0 t1 n [angles] : gros plan sur le buste, image par image, sous deux angles
from essai import *
qui,cl,t0,t1,n=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]);AN=[float(x) for x in (sys.argv[6] if len(sys.argv)>6 else '35,-50').split(',')]
with sync_playwright() as p:
    g=ouvrir(p,qui,900,600);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}')
    E('''async([qui,cl])=>{const C=await import('/jeu/src/corps.js'),P=await import('/jeu/src/poses.js'),S=await import('/jeu/src/partitions.js');const Tt=await import('three');G.decor('rempart');const K=G.heros;for(const q of G.EN){q.vivant=false;q.g.visible=false}const B={};for(const k in S.PIECES[qui])Object.defineProperty(B,k,{get:()=>S.PIECES[qui][k],enumerable:true,configurable:true});for(const[f,x]of[['defaites','DEFAITES'],['attitudes','ATTITUDES'],['imparables','ROUGES']]){const m=(await import('/jeu/src/'+f+'.js'))[x][qui];for(const k in m)B[k]=m[k]}B.assaut=(await import('/jeu/src/assaut.js')).ASSAUT[qui];((await import('/jeu/src/amples.js')).AMPLES[qui]||[]).forEach((c,i)=>B['a'+i]=c);if(S.EXTRA)Object.assign(B,S.EXTRA(qui));
     const c=window.C0=B[cl];window.tt=0;K.pos.set(0,0,0);K.cap=0;K.mode='';K.fk=1;K.de=null;K.piv.rotation.set(0,0,0);for(let i=0;i<20;i++)K.afficher(P.locale(C.lire(c,0)).p,.03);
     window.va=t=>{while(tt<t){tt+=1/60;const l=P.locale(C.lire(c,Math.min(tt,c.dur-.001)));if(c.arme!==undefined&&K.corps.sortir)K.corps.sortir(c.arme);K.afficher(l.p,1/60)}};window.vu=a=>{const A=a*Math.PI/180,h=K.os('spine01'),q=G.cam;q.fov=30;q.updateProjectionMatrix();q.position.set(h.x+Math.sin(A)*2.7,h.y+.15,h.z+Math.cos(A)*2.7);q.lookAt(h.x,h.y+.05,h.z);const U=G.m.U;U.rouge.value=U.vite.value=U.froid.value=U.encre.value=0;U.shk.value.set(0,0);G.m.caches.length=0;G.m.rendre(new Tt.Vector3(0,0,0),G.J.fx.groupe)}}''',[qui,cl])
    R=[]
    for i in range(n):
        t=t0+(t1-t0)*i/max(1,n-1);E('t=>va(t)',t)
        for a in AN:
            E('a=>vu(a)',a);q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))).crop((150,0,750,600)).resize((420,420));ImageDraw.Draw(q).text((8,6),f'{cl} {t:.2f}',fill='yellow');R.append(q)
    planche(R,8,f'out/cb_{qui}_{cl}.jpg');print(g.err)
