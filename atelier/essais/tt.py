# un grand en action : python tt.py code n pas "js(k,h,J,G)" [cam: jeu|x,y,z,tx,ty,tz,fov] [heros] [saut avant]
from essai import *
code=sys.argv[1];n=int(sys.argv[2]);pas=float(sys.argv[3]);js=sys.argv[4];cam=sys.argv[5] if len(sys.argv)>5 else 'jeu';he=sys.argv[6] if len(sys.argv)>6 else 'brother';W=int(os.environ.get('LG','640')) if 'os' in globals() else 640
with sync_playwright() as p:
    g=ouvrir(p,he,W,W*9//16 if W*9//16>=360 else 360);E=g.evaluate;R=[]
    E("""async([c,js,cam])=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');for(const q of G.EN){q.vivant=false;q.g.visible=false}const k0=await G.titans.prendre(c);G.vagueA(12);const h=G.heros;h.pos.set(0,0,-7);h.cap=G.J.camCap=0;const k=window.K_=G.naitre(c,0,6,false);G.m.ambiance(k.amb);k.etat='rode';k.t=0;k.att=99;k.capT=Math.PI;k.gr_=k.g2_=k.g3_=1;window.CAM=null;if(cam!='jeu'){const v=cam.split(',').map(Number);window.CAM=()=>{const q=G.cam,o=window.SUIT?K_.tp:{x:0,z:0};q.position.set(v[0]+o.x,v[1],v[2]+o.z);q.up.set(0,1,0);q.lookAt(v[3]+o.x,v[4],v[5]+o.z);q.fov=v[6]||50;q.updateProjectionMatrix()}}G.J.prise=null;av(.3);window.PAS=new Function('k','h','J','G',js+(js.includes('return')?'':';return null'));window.F_=PAS(k,h,G.J,G)}""",[code,js,cam])
    for i in range(n):
        E("s=>{G.heros.pv=100;G.heros.vivant=true;av(s);window.F_?.();if(window.CAM)CAM();}",pas);R.append(vue(g,f'{i} '+str(E("[K_.etat,K_.nomA||'',K_.t.toFixed(2),Math.round(K_.pv),Math.round(K_.garde),G.heros.etat].join(' ')"))))
    planche(R,4,'out/tt.jpg');print(g.err[:4]);g.context.browser.close()
