from essai import *
# md.py nom… : modèle sous plusieurs angles, en garde de statue
with sync_playwright() as p:
    g=ouvrir(p,'brother',440,560);g.evaluate('document.getElementById("hud").hidden=true');E=g.evaluate;R=[]
    E('''async()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.heros.g.visible=false;const A=await import('/jeu/src/acteur.js'),M=await import('/jeu/src/mouvements.js'),C=await import('/jeu/src/corps.js'),S=await import('three/addons/utils/SkeletonUtils.js'),T=await import('three');window.mt=async(n,p)=>{if(window.X)X.g.visible=false;const r=await G.charger(n);window.X=new A.Acteur(S.clone(r.x),r.infos,'statue',n=='golem'?1.2:1);G.m.s.add(X.g);X.pos.set(0,0,-8);const q=p=='genou'?M.ENNEMI.genou(1):p=='marche'?M.ENNEMI.marche(.3):M.ENNEMI.attente(1);X.afficher(C.direct(q),0);X.afficher(C.direct(q),0)};window.an=(a,d,h)=>{const c=G.cam;c.position.set(Math.sin(a)*d,h,-8+Math.cos(a)*d);c.lookAt(0,h*.83,-8)}}''')
    for n in sys.argv[1:]:
        for pz,V in(('attente',[(.35,2.9),(1.6,2.9),(3.0,2.9),(-.6,2.9)]),('marche',[(.6,2.9)]),('attente',[(.25,1.1)])):
            E('([n,p])=>mt(n,p)',[n,pz])
            for a,d in V:E('([a,d])=>an(a,d,d<2?1.68:1.15)',[a,d*(1.25 if n=='golem' else 1)]);R.append(vue(g,f'{n} {pz}'))
    planche(R,6,'out/md.jpg');im=Image.open('out/md.jpg');im.resize((im.width*3//4,im.height*3//4)).save('out/md.jpg',quality=90);print(g.err)
