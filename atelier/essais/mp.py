from essai import *
# mp.py : gros plans latéraux
quoi=sys.argv[1:] or ['f','t','o','g']
with sync_playwright() as p:
    g=ouvrir(p,'brother',360,360);E=g.evaluate
    E('''()=>{document.getElementById("hud").hidden=true;window.net=()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null}G.J.proj.vider();const h=G.heros;h.raz();h.pos.set(0,0,-10);G.J.camCap=0;h.inv=99;for(const c of G.J.monde.colonnes)c.g.visible=true};window.pose=(q,d,az)=>{const c=G.cam,a=q.cap+az;c.position.set(q.pos.x+Math.sin(a)*d,1.2*q.ech**.8,q.pos.z+Math.cos(a)*d);c.lookAt(q.pos.x,.95*q.ech,q.pos.z);c.updateMatrixWorld()}}''')
    R=[]
    def suite(c,z,prep,n,dt,d,az):
        E('([c,z])=>{net();window.Q=G.naitre(c,0,z,false);av(1.2);Q.att=9}',[c,z]);E(prep)
        for i in range(n):E('t=>{G.heros.inv=9;const n=Math.max(1,Math.round(t*60));for(let i=0;i<n;i++)G.pas(1/60)}',dt);E('([d,a])=>pose(Q,d,a)',[d,az]);R.append(vue(g,E('Q.etat+" "+(Q.mo||"")')))
    I='import("/jeu/src/mobs.js").then(m=>Q.attaquer(m.MOBS.%s,.08))'
    if 'f' in quoi:
        suite('f',-6,'Q.att=5',10,.09,3.2,1.2)
        for k in('fouet','toupie','envol'):suite('f',-7.6 if k!='envol' else -5,I%k,10,.09 if k!='toupie' else .1,3.4,1.4)
    if 't' in quoi:
        suite('t',0,'Q.att=5',10,.1,2.8,.9);suite('t',0,'Q.att=0',10,.09,2.6,.7);suite('t',0,'Q.att=0',10,.09,2.6,-1.4);suite('t',-7.8,I%'estoc',10,.07,3,1.4)
    if 'o' in quoi:
        for k in('rode','bond','griffe','mur'):suite('o',-5,{'rode':'0','bond':'Q.absente=false;Q.mo="rode";Q.preparer(G.J,G.heros,"bond")','griffe':'Q.pos.z=-8;Q.absente=false;Q.mo="rode";Q.preparer(G.J,G.heros,"griffe")','mur':'Q.absente=false;const p=G.J.monde.perchoirs()[8];Q.mo="mur";Q.mur=p;Q.t1=9;Q.y=2'}[k],10,.08,3.0,1.3 if k!='mur' else 2.6)
    if 'g' in quoi:suite('g',0,'Q.att=0',30,.14,8,1.0)
    planche(R,10,'out/mp.jpg');im=Image.open('out/mp.jpg');im.resize((im.width*6//10,im.height*6//10)).save('out/mp.jpg',quality=88);print(g.err)
