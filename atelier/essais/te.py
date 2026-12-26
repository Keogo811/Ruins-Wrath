# teintes : python te.py
from essai import *
with sync_playwright() as p:
    R=[]
    for n in('brother','kitsune','cuman'):
        g=ouvrir(p,n,420,560);E=g.evaluate;E("()=>{for(const q of document.querySelectorAll('body>*'))if(q.tagName!='CANVAS')q.style.visibility='hidden'}")
        for i in range(6):
            E("async([n,i])=>{const P=(await import('/jeu/src/progres.js')).progres;P.choisirTeinte(n,i);await G.choisir(n);const h=G.heros;for(let k=0;k<50;k++)G.pas(1/60);const c=G.cam;c.fov=40;c.updateProjectionMatrix();const p=h.pos,a=h.cap+.45;c.position.set(p.x+Math.sin(a)*3.9,p.y+1.35,p.z+Math.cos(a)*3.9);c.lookAt(p.x,p.y+.98,p.z)}",[n,i]);R.append(vue(g,f'{n} {i}'))
        print(g.err[:2]);g.context.browser.close()
    planche(R,6,'out/te.jpg');im=Image.open('out/te.jpg');im.resize((im.width*3//4,im.height*3//4)).save('out/te.jpg',quality=88)
