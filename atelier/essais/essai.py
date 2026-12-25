# essai automatique du prototype : page réelle, pas de temps commandés
from tir import *
import base64,io,sys
from PIL import Image,ImageDraw
def ouvrir(p,n,W=960,H=540):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_page(viewport=dict(width=W,height=H));g.err=[]
    g.on('console',lambda m:print('  >',m.text[:400]) if m.type in('error','warning') and 'GL Driver' not in m.text and 'ERR_' not in m.text else 0);g.on('pageerror',lambda e:(print('ERR',e),g.err.append(str(e))))
    def rt(r):
        u=r.request.url
        if 'three@0.170.0/' in u:r.fulfill(path='/home/claude/rw/node_modules/three/'+u.split('three@0.170.0/')[1],content_type='text/javascript')
        else:r.abort()
    g.route(lambda u:'127.0.0.1' not in u,rt)
    g.goto(f'http://127.0.0.1:{sv.server_port}/jeu/index.html');g.wait_for_timeout(1800)
    g.screenshot(path='out/j_choix.png');g.evaluate('window.requestAnimationFrame=()=>0');g.evaluate("document.getElementById('arene').click()");g.click(f'[data-n={n}]');g.wait_for_function('window.G&&G.heros&&!document.getElementById("pause").hidden',timeout=200000,polling=400);g.screenshot(path='out/j_pause.png')
    g.evaluate('''()=>{document.getElementById('pause').hidden=true;G.e.actif=true;window.av=(s)=>{const n=Math.round(s*60);for(let i=0;i<n;i++)G.pas(1/60)};window.cmd=(q,o)=>G.e.file.push({q,t:G.e.t,...o});G.regler('haute');}''');return g
DIAG='''()=>{const s=G.J.scene,V=[],ess=()=>{try{G.rendre();return null}catch(e){return e.message}};s.overrideMaterial=null;const a=ess();if(!a)return null;s.traverse(o=>{if(o.isMesh&&o.visible)V.push(o)});for(const o of V)o.visible=false;const R=[];if(ess())return 'sans maillage '+a;for(const o of V){o.visible=true;s.overrideMaterial=null;if(ess()){const m=o.material;R.push([o.name,o.type,o.geometry.type,m.type,m.uniforms?Object.entries(m.uniforms).map(([k,v])=>k+':'+(v.value?.constructor?.name||typeof v.value)):m.color?.constructor?.name].join())}o.visible=false}for(const o of V)o.visible=true;return a+JSON.stringify(R.slice(0,4))}'''
def vue(g,nom):
    d=g.evaluate(DIAG)
    if d:print('RENDU',nom,d)
    q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=88)));ImageDraw.Draw(q).text((400,6),nom,fill='yellow');return q
def planche(R,cols,out):
    w,h=R[0].size;o=Image.new('RGB',(w*cols,h*(-(-len(R)//cols))))
    for i,q in enumerate(R):o.paste(q,(i%cols*w,i//cols*h))
    o.save(out)

def recit(p,W=960,H=540):
    """Ouvre la page sur l'histoire : pas commandés à la main, sans boucle d'image."""
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_page(viewport=dict(width=W,height=H));g.err=[]
    g.on('console',lambda m:print('  >',m.text[:900]) if m.type in('error','warning') and 'GL Driver' not in m.text and 'ERR_' not in m.text and 'KHR' not in m.text else 0);g.on('pageerror',lambda e:(print('ERR',str(e)[:600]),g.err.append(str(e)[:300])))
    def rt(r):
        u=r.request.url
        if 'three@0.170.0/' in u:r.fulfill(path='/home/claude/rw/node_modules/three/'+u.split('three@0.170.0/')[1],content_type='text/javascript')
        else:r.abort()
    g.route(lambda u:'127.0.0.1' not in u,rt);g.add_init_script('window.requestAnimationFrame=()=>0;');g.goto(f'http://127.0.0.1:{sv.server_port}/jeu/index.html')
    g.wait_for_function('!document.getElementById("jouer").disabled||/pas ici/.test(document.getElementById("jouer").textContent)',timeout=240000,polling=400)
    g.evaluate('''()=>{window.av=(s)=>{const n=Math.round(s*60);for(let i=0;i<n;i++)G.pas(1/60)};window.cmd=(q,o)=>G.e.file.push({q,t:G.e.t,...o});G.regler('haute')}''');return g
