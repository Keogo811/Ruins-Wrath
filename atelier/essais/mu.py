# mu.py perso [decor] : course sur un mur puis assaut, en images
from essai import *
n=sys.argv[1];dec=sys.argv[2] if len(sys.argv)>2 else 'rempart'
with sync_playwright() as p:
    g=ouvrir(p,n,800,460);E=g.evaluate;g.add_style_tag(content='#pause,#annonce{display:none!important}')
    print(E('''d=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false}G.J.film=1;G.decor(d);const B=G.J.monde.boites.filter(b=>b.h>2.6&&Math.max(b.x1-b.x0,b.z1-b.z0)>5&&Math.hypot((b.x0+b.x1)/2,(b.z0+b.z1)/2)<22);B.sort((a,b)=>Math.max(b.x1-b.x0,b.z1-b.z0)-Math.max(a.x1-a.x0,a.z1-a.z0));window.BB=B;return JSON.stringify(B.map(b=>[b.x0,b.x1,b.z0,b.z1,b.h].map(x=>+x.toFixed(1))))}''',dec))
    R=[]
    for sens in (1,-1):
        E('''s=>{const b=BB[0],X=b.x1-b.x0<b.z1-b.z0,h=G.heros;h.raz();h.pv=100;const L=X?b.z1-b.z0:b.x1-b.x0,c=[(b.x0+b.x1)/2,(b.z0+b.z1)/2];const sx=Math.sign(-(X?c[0]:c[1]))||1;
          const f=X?(sx>0?b.x1:b.x0):(sx>0?b.z1:b.z0);if(X)h.pos.set(f+sx*1.7,0,c[1]-s*L*.42);else h.pos.set(c[0]-s*L*.42,0,f+sx*1.7);const a=X?Math.atan2(-sx*.42,s):Math.atan2(s,-sx*.42);G.J.camCap=a;h.cap=a;h.vloc=7;h.dv=null;const e=G.naitre('s',X?f+sx*5:c[0]+s*L*.3,X?c[1]+s*L*.3:f+sx*5,false);window.EE=e;e.naissance=9;e.dt0=0;e.att=99;G.e.bas.clear();G.e.bas.add('KeyW');G.e.bas.add('ShiftLeft');av(.42)}''',sens)
        for i in range(14):
            E('av(.06)');E('G.rendre()');R.append(vue(g,E("G.heros.etat+' '+(G.heros.mur?.q||'')+' y'+G.heros.pos.y.toFixed(1)")))
            if i==7:E("()=>{const h=G.heros;G.J.camCap=Math.atan2(EE.pos.x-h.pos.x,EE.pos.z-h.pos.z);cmd('coup')}")
        E('av(.5)')
    planche(R,5,f'out/mu_{n}.jpg');print(g.err)
