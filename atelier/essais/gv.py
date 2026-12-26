# les géants proposés, dans le rendu du jeu : python gv.py nom decor ech sortie [cam …] ; cam = x,y,z,rx,ry,rz,fov ; [heros=nom:x:z:cap] [cap=°] [js=…] [t=LxH]
exec(open('/home/claude/perso/ac.py').read().split("def prendre")[0].replace("quoi=sys.argv[1:] or ['histoire','traverse','arene','duel']","quoi=[]"))
def vues(nom,dec,ech,sortie,cams,heros='brother:0:-9:0',cap=0,js='',t=(960,540),pos=(0,0,0),cols=2):
    hn,hx,hz,hc=heros.split(':')
    with sync_playwright() as p:
        if dec[0]=='@':
            g=recit(p,*t);E=g.evaluate;E("n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",dec[1:]);g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n&&!G.recit.att",arg=dec[1:],timeout=300000,polling=300);g.wait_for_timeout(1200);E("()=>{for(let i=0;i<20;i++)G.pas(1/60);G.recit.cine=null}");E(CACHE);E(OUT)
            if hn!='brother':E("async n=>{}",hn)
        else:
            g=ouvrir(p,hn,*t);E=g.evaluate;E(CACHE);E(OUT);E("d=>{G.decor(d);for(let i=0;i<20;i++)G.pas(1/60)}",dec)
        E("""async([n,e,cap,p,hx,hz,hc])=>{vider();const h=G.heros;poser(h,C.lire({...{}},0)??0,0,0,0,0,0)}""" if 0 else """async([n,e,cap,p,hx,hz,hc])=>{vider();const h=G.heros;h.pos.set(hx,G.J.monde.sol(hx,hz,9)||0,hz);h.cap=hc;const D=C.direct({de:h.nom,...structuredClone(K.GARDES[h.nom])},h.nom=='brother'?'L':'R');h.fk=1;for(let i=0;i<60;i++){h.corps.vent=.8;h.afficher(D,1/60)}
          const m=await G.charger('../../out/'+n);window.GE=m.x;m.x.scale.setScalar(e);m.x.rotation.y=cap*Math.PI/180;m.x.position.set(...p);m.x.traverse(o=>{if(o.isMesh&&/^feu/.test(o.name+(m.brut[o.name]?.name||''))){const f2=/feu2/.test(o.name+m.brut[o.name].name);o.material=new T.MeshBasicMaterial({color:new T.Color(f2?'#ffb02e':'#ff6a14').multiplyScalar(f2?1.15:1.1)});o.castShadow=false}});G.J.scene.add(m.x)}""",[nom,ech,cap,list(pos),float(hx),float(hz),float(hc)*3.14159/180])
        if js:E("async()=>{%s}"%js)
        R=[]
        for i,c in enumerate(cams):
            E("""c=>{const q=G.cam;q.fov=c[6];q.position.set(c[0],c[1],c[2]);q.up.set(0,1,0);q.lookAt(c[3],c[4],c[5]);if(c[7])q.rotateZ(c[7]);q.updateProjectionMatrix();q.updateMatrixWorld();const h=G.heros.pos.clone();G.m.rendre(window.CENTRE||h,G.J.fx.groupe)}""",list(c))
            q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=94)));q.save(f'/home/claude/perso/out/{sortie}_{i}.jpg',quality=94);R.append(q)
        planche(R,cols,f'/home/claude/perso/out/{sortie}.jpg');print(g.err[:3]);g.context.browser.close()
if __name__=='__main__':
    n,d,e,s,*r=sys.argv[1:];k={};c=[]
    for a in r:
        if a[0] in'-0123456789':c.append([float(x) for x in a.split(',')])
        else:q,v=a.split('=',1);k[q]=v
    if 't' in k:k['t']=tuple(map(int,k['t'].split('x')))
    if 'pos' in k:k['pos']=tuple(map(float,k['pos'].split(',')))
    if 'cap' in k:k['cap']=float(k['cap'])
    vues(n,d,float(e),s,c,**k)
