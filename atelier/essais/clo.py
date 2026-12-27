# cherche des doubles de Brother ou Kitsune : python clo.py étape graine secondes [adresse]
from essai import *
src=open('cp7.py').read();B=src[src.index("B='''")+5:src.index("'''\nwith")].replace('\\\\d','\\d')
et,gr,D_=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);ad=float(sys.argv[4]) if len(sys.argv)>4 else .8
with sync_playwright() as p:
    g=recit(p,480,270);E=g.evaluate;R=[]
    E("E_=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=E_;b.click()}",et)
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=300000,polling=300);g.wait_for_timeout(1200);E(B,[ad,'brother'])
    E("s=>{let a=s*7919+17;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}",gr)
    E("""async()=>{const id={};for(const n of['brother','kitsune']){const c=await G.charger(n);c.x.traverse(o=>{if(o.isMesh)id[o.geometry.attributes.position.count]=n})}window.DBL=()=>{const c={brother:new Set(),kitsune:new Set()};for(const r of G.J.scene.children){if(!r.visible)continue;r.traverseVisible(o=>{if(o.isSkinnedMesh&&id[o.geometry.attributes.position.count])c[id[o.geometry.attributes.position.count]].add(r)})}return c};window.LOG=[];let etat='';const P0=G.pas;let n=0;G.pas=dt=>{P0(dt);if(n++%6)return;const c=DBL(),s=['brother','kitsune'].map(k=>c[k].size).join('/')+(G.recit.cine?' cine':'')+(G.J.sc?.en?' sc':'')+' '+G.heros.etat;if(c.brother.size>1||c.kitsune.size>1){const w=G.recit.etape+' '+s;if(w!=etat){etat=w;LOG.push([bot.t.toFixed(1),w,[...c.brother,...c.kitsune].map(g=>g.position.toArray().map(x=>+x.toFixed(1)).join(',')).join(' | ')])}}else etat=''}}""")
    n0=0
    for i in range(int(D_/2)):
        x=E("s=>jouer(s)",2);
        if i%3==2:E("()=>window.cmd('changer')") if False else E("()=>G.recit.duo?.relais?.()")
        L=E("LOG")
        if len(L)>n0:
            for l in L[n0:n0+4]:print(l,flush=True)
            n0=len(L);R.append(vue(g,str(L[-1][:2])))
        if g.err:break
    print('FIN',x[:5],len(L),g.err[:3])
    if R:planche(R[:16],4,'out/clo.jpg')
    g.context.browser.close()
