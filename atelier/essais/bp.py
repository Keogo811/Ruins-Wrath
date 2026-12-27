# portraits des maîtres pour l'écran de duel
from essai import *
from PIL import Image
import io as io_
V={'T':("k.capT=Math.PI-.55;k.etat='rode'","4.05,1.78,-13.33,-0.36,4.64,0.00,44.00"),
'V':("k.capT=Math.PI-.5","6.10,1.95,-15.86,-0.37,9.27,0.00,54.00"),
'B':("k.capT=Math.PI-.15;k.etat='frappe';k.nomA='cri';k.t=.9;k.vt=0;k.IM=[];k.ncri=0;k.kcri=9","1.62,3.56,-11.66,0.00,8.42,0.00,46.00"),
'S':("k.capT=Math.PI-.62;k.etat='rode';k.l=function(n,v){return n=='tp'?-6:n=='inc'?6:n=='an'?1.0:v}","2.3,1.5,-13.2,-.7,5.4,0,54"),
'M':("k.capT=Math.PI-.55;k.debut();k.etat='frappe';k.nomA='tapis';k.t=1.0;k.vt=0;k.IM=[];k.dur=9","4.06,2.03,-12.47,0.87,4.64,0.00,50.00")}
def prise(g,n):
    b=g.screenshot(type='png');im=Image.open(io_.BytesIO(b)).convert('RGB');w,h=im.size;c=int(h*1.12);im=im.crop(((w-c)//2,0,(w+c)//2,h)).resize((627,560),Image.LANCZOS);im.save(f'jeu/img/b-{n}.webp',quality=86,method=6);im.save(f'out/b-{n}.png');return im
R=[]
with sync_playwright() as p:
    g=ouvrir(p,'brother',1120,900);E=g.evaluate
    E("()=>{G.decor('cirque');G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12);G.heros.pos.set(0,0,-26);G.heros.g.visible=false}")
    CAM="""v=>{const q=G.cam;q.position.set(v[0],v[1],v[2]);q.up.set(0,1,0);q.lookAt(v[3],v[4],v[5]);q.fov=v[6];q.updateProjectionMatrix();q.updateMatrixWorld();G.heros.g.visible=false;G.m.perce=false;G.m.rendre(G.heros.pos.clone().set(0,0,0),G.J.fx.groupe)}"""
    for c in V:
        js,cam=V[c]
        E("""async([c,js])=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.effacer?.()}const k0=await G.titans.prendre(c);const h=G.heros,J=G.J;h.pos.set(0,0,-26);const k=window.K_=G.naitre(c,0,0,false);G.m.ambiance(k.amb);k.etat='rode';k.att=99;k.gr_=k.g2_=k.g3_=1;k.capT=Math.PI;k.maj(.02,J);const f=new Function('k','J',js);k.tp.set(0,0,0);f(k,J);for(let i=0;i<50;i++){k.tp.set(0,0,0);k.vt=0;const cp=k.capT;k.dtA=1/60;k.pose_+=1/60;k.animer(1/60,J);k.rig.maj();k.capT=cp;(await import('/jeu/src/halo.js')).majHalos(1/60,i/60)}for(const a of k.AR||[])a.maj(.3,J)}""",[c,js])
        E(CAM,[float(x) for x in cam.split(',')]);R.append(prise(g,c))
    # le Champion
    E("""async()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.effacer?.()}const J=G.J;const k=G.naitre('k',0,0,false);k.naissance=9;k.cap=Math.PI-.3;k.att=99;G.m.ambiance(G.titans?undefined:undefined);for(let i=0;i<40;i++){k.pos.set(0,0,0);k.cap=Math.PI-.3;k.etat='marche';k.att=99;k.maj(1/60,J);k.pos.set(0,0,0);k.cap=Math.PI-.3;(await import('/jeu/src/halo.js')).majHalos(1/60,i/60)}k.maj3d()}""");E(CAM,[1.0,.9,-5.6,0,2.0,0,38]);R.append(prise(g,'k'))
    # les Mains
    E("""async()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.effacer?.()}const J=G.J,c=J.chefMains,V=(x,y,z)=>G.heros.pos.clone().set(x,y,z);G.m.ambiance((await import('/jeu/src/titans.js')).TITANS.B.amb);c.debut({C:V(0,0,0),dos:0,pv1:800,pv2:600});c.a.dorer2(true);c.b.dorer2(true);c.roue.but=1;c.roue.lev=1;for(let i=0;i<60;i++){for(const k of[c.a,c.b]){k.scene=true;k.pos.set(-k.cote*2.6,0,1.2);k.alt=2.7+.4*k.cote;k.RT=[-.95,Math.PI,k.cote*.35];k.roul=0;k.pose([.3,.05,.0,.05,.12],20);k.modeler(1/60)}c.roue.dessiner(1/60,J);(await import('/jeu/src/halo.js')).majHalos(1/60,i/60)}}""");E(CAM,[0,1.0,-8.6,0,4.6,6,60]);R.append(prise(g,'H'))
    print(g.err[:3]);g.context.browser.close()
W=Image.new('RGB',(627*4,560*2));[W.paste(im,((i%4)*627,(i//4)*560)) for i,im in enumerate(R)];W.resize((1672,746)).save('out/bp.jpg')
