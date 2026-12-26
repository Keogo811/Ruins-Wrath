# extraits pour le README : python cw.py nom…   (images dans out/cw/nom_####.jpg)
from essai import *
import os,subprocess,shutil
CACHE="()=>{for(const i of ['toast','passer','nfo','score','msg','consigne'])document.getElementById(i).style.opacity=0;document.getElementById('hud').style.opacity=0}"
def film(g,nom,n,avant=None,pas=2,W=640):
    d='out/cw';os.makedirs(d,exist_ok=True)
    for f in os.listdir(d):
        if f.startswith(nom+'_'):os.remove(d+'/'+f)
    for i in range(n):
        g.evaluate("([a,n,i])=>{for(let k=0;k<n;k++){a&&Function('i','k',a)(i,k);G.pas(1/60)}G.rendre()}",[avant,pas,i])
        open(f'{d}/{nom}_{i:04d}.jpg','wb').write(g.screenshot(type='jpeg',quality=90))
def etape(g,n):
    g.evaluate("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",n)
    g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n",arg=n,timeout=200000,polling=300);g.wait_for_timeout(1200);g.evaluate(CACHE)
VIDE="for(const q of G.EN){q.lache?.();q.vivant=false;q.scene=null;q.g.visible=false}"
quoi=sys.argv[1:]
with sync_playwright() as p:
    if 'ensemble' in quoi or 'ensemble2' in quoi or 'oeil' in quoi or 'fin' in quoi or 'malentendu' in quoi:
        g=recit(p,640,360);E=g.evaluate
        for nom,c,i in(('ensemble','brother',0),('ensemble2','kitsune',1)):
            if nom not in quoi:continue
            etape(g,'d3');E("([c,i])=>{for(let k=0;k<30;k++)G.pas(1/60);"+VIDE+"const D=G.recit.duo;if(G.heros.nom!=c)D.echanger();const h=G.heros;h.etat='libre';h.pos.set(0,0,46);h.cap=0;G.J.camCap=0;const co=D.comp;co.pos.set(3.2,0,44.2);co.etat='libre';co.ko=0;const q=G.EN.filter(q=>q.type==(i?'danseuse':'statue'))[0];q.J=G.J;q.naitre(.4,47.4,false);q.naissance=99;q.dt0=0;q.pv=8;q.etat='faible';q.faible=9;window.Q=q}",[c,i])
            if i:E("async()=>{const m=await import('/jeu/src/deux.js');m.ENSEMBLE.kitsune.reverse()}")
            E("()=>{G.pas(1/60);G.heros.executer(Q,G.J)}");film(g,nom,66 if not i else 74)
        if 'malentendu' in quoi:etape(g,'d1c');film(g,'malentendu',150)
        if 'oeil' in quoi:etape(g,'m5c');E('()=>{for(let i=0;i<7.4*60;i++)G.pas(1/60)}');film(g,'oeil',170,pas=2)
        if 'fin' in quoi:etape(g,'m6c');E("()=>{for(let i=0;i<28.9*60;i++)G.pas(1/60)}");film(g,"fin",176,pas=3)
        print(g.err[:3],E('JSON.stringify(window.LG||0)'));g.context.browser.close()
    for nom,n,titre,cible in(('sculpteur','brother','Le sculpteur','danseuse'),('fourreau','kitsune','Le bruit du fourreau','porcelaine'),('siege','cuman','Prenez place','statue')):
        if nom not in quoi:continue
        g=ouvrir(p,n,640,360);E=g.evaluate;E(CACHE);E("()=>{G.decor('nef')}")
        E("async([t,c])=>{const A=(await import('/jeu/src/arts.js')).ARTS;"+VIDE+"const H=G.heros,J=G.J;H.raz();H.pos.set(0,0,-3);H.cap=0;J.camCap=0;const q=G.EN.filter(q=>q.type==c)[0];q.J=J;q.naitre(0,-1.6,false);q.J=J;q.naissance=99;q.dt0=0;q.pv=8;q.etat='faible';q.faible=9;const w=G.EN.filter(q=>q.type=='statue')[2];w.J=J;w.naitre(3.5,3,false);w.J=J;w.naissance=99;w.att=99;const C=A[H.nom].exec.find(q=>q.titre==t);H.tirage.exec={suivant:()=>C};for(let i=0;i<20;i++)G.pas(1/60);H.executer(q,J)}",[titre,cible])
        film(g,nom,100);print(nom,g.err[:3]);g.context.browser.close()
    if 'porcelaine' in quoi:
        g=ouvrir(p,'brother',640,360);E=g.evaluate;E(CACHE);E("()=>{"+VIDE+"const H=G.heros,J=G.J;H.raz();H.pos.set(0,0,-3);H.cap=0;J.camCap=0;const q=G.EN.filter(q=>q.type=='porcelaine')[0];q.J=J;q.naitre(.2,1.2,false);q.J=J;q.naissance=99;q.dt0=0;q.att=9;window.Q=q;for(let i=0;i<30;i++)G.pas(1/60)}")
        E("()=>{G.heros.pos.set(-1.2,0,-2.6);Q.pos.set(.3,0,1.6);G.J.camCap=G.heros.cap=.34;G.J.prise=()=>{const c=G.cam;c.fov=42;c.updateProjectionMatrix();c.up.set(0,1,0);c.position.set(3.9,1.5,-1.9);c.lookAt(-.1,1.35,.4)}}")
        film(g,'porcelaine',150,"const q=Q,J=G.J,h=G.heros,t=i*2+k;q.att=Math.max(q.att,3);if(q.etat!='eclats'&&q.vivant){q.pos.set(.3,0,1.6);q.cap=h.cap+Math.PI}G.e.tir=t>6&&t<34||t>116&&t<132;if(t==34){q.pv=1;q.blesser(9999,'torse',[.4,.5,0],1.2,h.pos.clone().set(.5,0,1.2),J)}if(t==128&&q.etat=='eclats'){const o=h.canon();J.fx.tir(o.p,q.os('head'));q.blesser(40,'torse',[0,1,0],1,h.pos.clone().set(0,0,2),J)}");print(g.err[:3],E('JSON.stringify(window.LG||0)'));g.context.browser.close()
