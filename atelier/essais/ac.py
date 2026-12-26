# les quatre tableaux de l'accueil : fond et personnages découpés. python ac.py histoire traverse arene duel
from essai import *
import numpy as np,cv2,os
quoi=sys.argv[1:] or ['histoire','traverse','arene','duel'];os.makedirs('out/ac',exist_ok=True)
CACHE="()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}"
OUT="""async()=>{window.T=await import('three');window.C=await import('./src/corps.js');window.K=await import('./src/mouvements.js');window.B=(await import('./src/brises.js')).BRIS;window.A=(await import('./src/arts.js')).ARTS;window.AC=await import('./src/acteur.js');window.SK=await import('three/addons/utils/SkeletonUtils.js');
 window.vider=()=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.scene=null;q.g&&(q.g.visible=false)}G.J.foule?.vider();G.J.civils?.vider()};
 window.poser=(a,p,x,y,z,cap,n=40)=>{a.g.visible=true;a.pos.set(x,y,z);a.cap=cap;a.fk=1;for(let i=0;i<n;i++)a.afficher(p,1/60)};
 window.acteur=async(n,g)=>{const m=await G.charger(n),a=new AC.Acteur(SK.clone(m.x),m.infos,g);G.J.scene.add(a.g);return a};
 window.cadre=(p,r,f)=>{const c=G.cam;c.fov=f;c.position.set(...p);c.up.set(0,1,0);c.lookAt(...r);c.updateProjectionMatrix();c.updateMatrixWorld();window.CAD=[p,r,f]};window.PERS=[];window.scene=(P,az,h,f)=>{const d=[Math.sin(az),Math.cos(az)],q=[-d[1],d[0]];cadre(P,[P[0]+d[0]*5,h,P[2]+d[1]*5],f);return(r,a)=>[P[0]+d[0]*a+q[0]*r,0,P[2]+d[1]*a+q[1]*r]}}"""
def prendre(g,nom):
    E=g.evaluate;im=[]
    for v in(1,0):
        E("v=>{for(const o of PERS)o.visible=!!v;G.rendre();G.rendre()}",v);d=g.screenshot(type='png');im.append(cv2.imdecode(np.frombuffer(d,np.uint8),1))
    a,b=im;d=np.abs(a.astype(int)-b).max(2);m=(d>10).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));inv=cv2.bitwise_not(m);n,l,s,_=cv2.connectedComponentsWithStats(inv);
    for i in range(1,n):
        if s[i,4]<900:m[l==i]=255
    n,l,s,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if s[i,4]<60:m[l==i]=0
    m=cv2.GaussianBlur(m,(3,3),0);cv2.imwrite(f'out/ac/{nom}-fond.png',b);cv2.imwrite(f'out/ac/{nom}-pers.png',np.dstack([a,m]));cv2.imwrite(f'out/ac/{nom}.jpg',a,[1,90])
with sync_playwright() as p:
    if 'histoire' in quoi:
        g=recit(p,1920,1080);E=g.evaluate
        E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",'m6c')
        g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape=='m6c'",timeout=200000,polling=300);g.wait_for_timeout(1000);E("()=>{for(let i=0;i<20;i++)G.pas(1/60)}");E(CACHE);E(OUT)
        E("""()=>{const h=G.heros,U=G.m.U;U.paup.value=0;U.vu.value=.0;U.casse.value=1;U.pup.value=.10;U.oR.value=.50;U.od.value.set(.33,.40,-.93).normalize();vider();G.recit.cine=null;
         G.J.scene.traverse(o=>{if(o.isMesh&&o!==0&&o.userData.m===undefined){}});
         const p=C.direct({de:'brother',...structuredClone(K.GARDES.brother),c:[0,-.05,0],b:[-2,-14,0],t:[10,-10,0],h:[14,26,0],pl:[.16,0,.14,16,0],pr:[.16,0,-.12,24,0],ml:[.30,-.80,.22],ol:[[.05,-.8,.6],[0,.6,.8]],mr:[.36,-.78,.14],or:[[-.05,-.9,.4],[0,.4,.9]]},'L');
         const S=scene([11.0,.62,-199.0],Math.PI-.02,2.05,50),v=S(1.02,2.75);poser(h,p,v[0],0,v[2],.12,80);PERS.push(h.g)}""")
        prendre(g,'histoire');print(g.err);g.context.browser.close()
    if 'traverse' in quoi:
        g=ouvrir(p,'brother',1920,1080);E=g.evaluate;E(CACHE);E(OUT);E("()=>{G.decor('nef')}")
        E("""async()=>{vider();G.heros.g.visible=false;const f=await acteur('fileuse','statue'),q=await acteur('porcelaine','statue');
         const S=scene([.35,.75,-3.0],.10,1.62,44),a=S(.95,4.0),b=S(2.45,4.6);poser(f,C.lire(B.offre,1),a[0],.28,a[2],Math.PI+.30,70);poser(q,C.direct(K.GARDES.porc),b[0],0,b[2],Math.PI+.75,60);PERS.push(f.g,q.g)}""")
        prendre(g,'traverse');print(g.err);g.context.browser.close()
    if 'arene' in quoi:
        g=ouvrir(p,'kitsune',1920,1080);E=g.evaluate;E(CACHE);E(OUT)
        E("""async()=>{vider();const h=G.heros,c=await acteur('cuman','cuman');const S=scene([-1.2,.62,-2.9],.62,1.55,44),a=S(.75,3.6),b=S(2.15,4.5);poser(h,C.direct({de:'kitsune',...structuredClone(K.GARDES.kitsune)}),a[0],0,a[2],Math.PI+.62+.25,60);poser(c,C.direct({de:'cuman',...structuredClone(K.GARDES.cuman)}),b[0],0,b[2],Math.PI+.62+.45,60);PERS.push(h.g,c.g)}""")
        prendre(g,'arene');print(g.err);g.context.browser.close()
    if 'duel' in quoi:
        g=ouvrir(p,'brother',1920,1080);E=g.evaluate;E(CACHE);E(OUT);E("()=>{G.decor('rivage')}")
        E("""async()=>{vider();const h=G.heros,k=await acteur('kitsune','kitsune');
         const z=.20,S=scene([.5,.7,-3.9],z,1.50,44),a=S(2.25,4.3),b=S(.15,4.4);poser(h,C.lire(A.brother.combo[0],.10),a[0],0,a[2],Math.PI/2+z,40);poser(k,C.direct({de:'kitsune',...structuredClone(K.GARDES.kitsune)}),b[0],0,b[2],-Math.PI/2+z,60);PERS.push(h.g,k.g)}""")
        prendre(g,'duel');print(g.err);g.context.browser.close()
