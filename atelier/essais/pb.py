# poses de parcours vues de près
from essai import *
with sync_playwright() as p:
    for n in ['brother','kitsune','cuman']:
        g=ouvrir(p,n,420,420);E=g.evaluate;R=[];E("document.getElementById('hud').hidden=true")
        E('''()=>{window.pr=(s)=>{const n=Math.round(s*60);for(let i=0;i<n;i++){for(const q of G.EN)if(!q.garder){q.vivant=false;q.g.visible=false}G.vagueA(0);G.pas(1/60)}};window.poser=(x,y,z,c)=>{const h=G.heros;h.raz();h.pos.set(x,y,z);G.J.camCap=c;h.cap=c;G.J.pente=-.13;G.e.bas.clear();G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")};window.pres=(dx,dy,dz)=>{const c=G.cam,h=G.heros.pos;c.position.set(h.x+dx,h.y+1+dy,h.z+dz);c.up.set(0,1,0);c.lookAt(h.x,h.y+.9,h.z);c.fov=45;c.updateProjectionMatrix();c.updateMatrixWorld()}}''')
        def V(t,*a):
            E('a=>pres(...a)',a);R.append(vue(g,t))
        E('()=>{poser(21.6,0,-6,.25);pr(.2);cmd("saut");pr(.3)}')
        for i in range(3):V(n+' mur',-2.0,.2,1.6);E('pr(.09)')
        V('arr',-.6,.3,-2.6);V('face',-.6,.3,2.6)
        E('()=>{poser(19,0,2,Math.PI/2);pr(.80)}');V('paroi',0,.1,2.8);E('pr(.08)');V('paroi',-1.6,.1,2.2);E('pr(.18)')
        for i in range(4):V('rebord '+E('G.heros.mur?.q||G.heros.etat'),-.6,.2,2.6);E('pr(.08)')
        E('()=>{poser(-7.5,0,9,-Math.PI/2);pr(.2)}')
        for i in range(3):V('bas '+E('G.heros.mur?.q||G.heros.etat'),.4,.2,2.8);E('pr(.07)')
        E('()=>{poser(0,0,-8,0);const q=G.naitre("g",0,0,false);q.garder=1;q.naissance=9;q.cap=Math.PI;window.K=q;q.att=9;pr(.35);cmd("saut");pr(.45)}');V('escalade',2.6,.3,-1.6);E('pr(.18)');V('escalade',2.6,.3,-1.6);E('pr(1.0)');V('juché',2.2,.4,2.4);E('()=>{cmd("coup");pr(.10)}');V('lève',2.2,.4,2.4);E('pr(.08)');V('plante',2.2,.4,2.4)
        planche(R,10,f'out/pb_{n}.jpg');print(g.err);g.close()
