from essai import *
with sync_playwright() as p:
    R=[]
    for n in ['brother','kitsune','cuman']:
        g=ouvrir(p,n,760,940);E=g.evaluate
        for t in range(6):
            E("""async([n,t])=>{const P=await import('/jeu/src/progres.js'),K=await import('/jeu/src/mouvements.js'),C=await import('/jeu/src/corps.js');P.progres.choisirTeinte(n,t);await G.choisir(n);G.decor({brother:'rempart',kitsune:'lycoris',cuman:'ruines'}[n]);G.J.ecole=null;for(const q of G.EN){q.vivant=false;q.g.visible=false}const h=G.heros;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');h.pos.set(0,0,0);h.cap=Math.PI+(n=='kitsune'?-.25:.25);const D=C.direct({de:n,...structuredClone(K.GARDES[n])},n=='brother'?'L':'R');h.fk=1;for(let i=0;i<50;i++){h.corps.vent=.6;h.afficher(D,1/60)}const c=G.cam;c.fov=30;const q={brother:[-.7,.80,-3.35,1.02],kitsune:[1.0,.82,-3.45,1.14],cuman:[-.8,.92,-3.9,1.26]}[n];c.position.set(q[0],q[1],q[2]);c.up.set(0,1,0);c.lookAt(0,q[3],0);c.updateProjectionMatrix();c.updateMatrixWorld();G.m.U.encre.value=0;G.m.rendre(h.pos.clone(),G.J.fx.groupe)}""",[n,t])
            R.append(vue(g,''));R[-1].resize((608,752),Image.LANCZOS).save(f'jeu/img/{n}-{t}.webp',quality=80)
        print(n,g.err[:2]);g.context.browser.close()
    planche([q.resize((380,470)) for q in R],6,'out/teint.jpg')
