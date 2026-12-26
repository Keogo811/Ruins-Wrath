# séquences d'attaque des nouveaux ennemis : python ev.py e|w état_js n pas [cap caméra]
from essai import *
c,js,n,pas=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]);cam=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [70,4.6,1.5,1.1];Z=float(sys.argv[6]) if len(sys.argv)>6 else 4
with sync_playwright() as p:
    g=ouvrir(p,'brother',560,420);E=g.evaluate;E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
    E("async()=>{window.B=(await import('./src/brises.js')).BRIS}")
    E('''([c,js,z])=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.J.foule.vider();const h=G.heros;h.raz();h.pos.set(0,0,0);h.cap=0;G.J.camCap=0;window.e=G.naitre(c,0,z,false);e.naissance=9;e.cap=Math.PI;e.att=9;e.tl=99;av(.3);e.pos.set(0,0,z);(0,eval)(js)}''',[c,js,Z])
    R=[]
    for i in range(n):
        E('([a,d,h,y,s])=>{G.heros.pv=100;av(s);const m=e.pos.clone().lerp(G.heros.pos,.4),c=G.cam,k=a*Math.PI/180;c.position.set(m.x+Math.sin(k)*d,h,m.z+Math.cos(k)*d);c.lookAt(m.x,y,m.z);c.fov=50;c.updateProjectionMatrix();c.updateMatrixWorld();G.rendre()}',[*cam,pas]);R.append(vue(g,f'{(i+1)*pas:.2f}'))
    planche(R,4,'out/ev.jpg');print(g.err)
