# vitrine : le vrai jeu, mis en scène plan par plan. vt.py apercu|film plan...
from fm import recit as _x
from rq import *
import essai,json,os,time,subprocess
MES=240/178;FPS=30
def page(p,W,H,graine):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_page(viewport=dict(width=W,height=H));g.err=[]
    g.on('console',lambda m:print('  >',m.text[:300]) if m.type=='error' and 'ERR_' not in m.text else 0);g.on('pageerror',lambda e:(print('ERR',str(e)[:500]),g.err.append(str(e)[:200])))
    def rt(r):
        u=r.request.url
        if 'three@0.170.0/' in u:r.fulfill(path='/home/claude/rw/node_modules/three/'+u.split('three@0.170.0/')[1],content_type='text/javascript')
        else:r.abort()
    g.route(lambda u:'127.0.0.1' not in u,rt);g.add_init_script('window.requestAnimationFrame=()=>0;{let a=%d;Math.random=()=>(a=(a*16807)%%2147483647)/2147483647}'%(graine*7919+17));g.goto(f'http://127.0.0.1:{sv.server_port}/jeu/index.html')
    g.wait_for_function('!document.getElementById("jouer").disabled',timeout=240000,polling=400);g.evaluate("c=>{const s=document.createElement('style');s.id='cache_';s.textContent=c;document.head.append(s)}",STYLE);return g
STYLE='''body>*:not(canvas):not(#carte){opacity:0!important}#carte{position:fixed;inset:0;pointer-events:none;z-index:9;font-family:inherit;overflow:hidden}
#carte .m{position:absolute;right:2.1vw;bottom:2.4vh;color:#fff;font-weight:600;font-size:1.55vw;letter-spacing:.02em;text-shadow:0 0 3px #000,0 1px 4px #000}
#carte .n{position:absolute;left:5.2vw;bottom:9vh;color:#f6f2ea;text-transform:uppercase;font-weight:900;font-size:10.4vw;line-height:.82;letter-spacing:-.02em;-webkit-text-stroke:1.1vw #0b0b0e;paint-order:stroke fill}
#carte .n i{display:block;height:.9vw;width:30vw;background:var(--k);margin-bottom:1.6vw}
#carte .t{position:absolute;left:0;right:0;top:7vh;text-align:center;color:#f6f2ea;text-transform:uppercase;font-weight:900;font-size:13.5vw;line-height:.80;letter-spacing:-.025em;-webkit-text-stroke:1.3vw #0b0b0e;paint-order:stroke fill}'''
OUTILS='''async()=>{const T=await import('three'),A=(await import('/jeu/src/arts.js')).ARTS,S=await import('/jeu/src/sons.js'),{direct}=await import('/jeu/src/corps.js');const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),PI=Math.PI;
 const c=document.createElement('div');c.id='carte';document.body.append(c);c.innerHTML='<div class=m>In-engine footage</div>';
 const Z=window.Z={T,A,V,PI,t:0,js:[],cmds:[],carte:h=>{c.innerHTML=h+'<div class=m>In-engine footage</div>'},direct,
  l:x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},mix:(a,b,k)=>a+(b-a)*k,
  async prendre(n,dec){document.getElementById('accueil').hidden=true;await G.choisir(n);G.decor(dec);G.J.ecole=null;G.regler('haute');G.e.actif=true;document.getElementById('pause').hidden=true;Z.h=G.heros;Z.J=G.J;G.J.film=true;Z.net();Z.h.piv.visible=true},
  net(){for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false;q.scene=null}Z.J.proj.vider();Z.J.foule?.vider();Z.J.maree.O=[];Z.J.maree.vivant=false;Z.J.mcx.vider();Z.h.raz();Z.h.fureur=100;Z.h.pv=100;Z.J.prise=null;Z.J.effroi=0},
  heros(x,z,cap){Z.h.pos.set(x,0,z);Z.h.cap=cap;Z.J.camCap=cap;Z.J.pente=.05},
  mob(k,x,z,o={}){const q=G.naitre(k,x,z,!!o.geant);if(!q)return null;q.J=Z.J;q.pos.set(x,0,z);if(!o.surgir){q.naissance=99;q.dt0=0}if(o.cap!==undefined)q.cap=o.cap;if(o.fige){q.etat='sonne';q.sonne=99}if(o.faible){q.etat='faible';q.faible=99}if(o.pv)q.pv=q.pv0=o.pv;if(o.att!==undefined)q.att=o.att;return q},
  exec(q,L,i){const C=A[Z.h.nom][L][i],X=Z.h.tirage.exec;Z.h.tirage.exec={suivant:()=>C};Z.h.executer(q,Z.J);Z.h.tirage.exec=X},
  marche(on,court){G.e.direction=()=>on?[0,1,1]:[0,0,0];G.e.bas.clear();if(on){G.e.bas.add('KeyW');if(court)G.e.bas.add('ShiftLeft')}},
  cam(f){Z.J.prise=(dt,camP,reg)=>{const[x,y,z,a,b,d,fv,r]=f(Z.t);G.cam.fov=fv;G.cam.updateProjectionMatrix();G.cam.position.set(x,y,z);const s=G.m.U.shk.value;G.cam.up.set(0,1,0);G.cam.lookAt(a,b,d);if(r)G.cam.rotateZ(r);G.cam.updateMatrixWorld();camP.set(x,y,z);reg.set(a-x,b-y,d-z).normalize().multiplyScalar(.3).add(camP);Z.J.vue=Z.J.camCap}},
  parer(r=.16){const h=Z.h,q=Z.J.parable(h);if(q&&q.menace<r&&h.etat=='libre'&&!(Z.tp>Z.t)){Z.tp=Z.t+.3;h.tclic=-9;cmd('coup')}},
  a(t,f){Z.cmds.push([t,f])},frame:null,
  async camp(n,t0){const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click();const dodo=x=>new Promise(r=>setTimeout(r,x));for(let i=0;i<900;i++){await dodo(100);if(G.recit?.libre&&G.recit.actif&&G.recit.etape==n&&!G.recit.att)break}await dodo(1500);G.regler('haute');Z.h=G.heros;Z.J=G.J;G.J.film=true;for(let i=0;i<Math.round(t0*60);i++)G.pas(1/60);Z.h=G.heros}};
 S.temoin.f=(...a)=>Z.js.push([+Z.t.toFixed(3),...a]);window.cmd=(q,o)=>G.e.file.push({q,t:G.e.t,...o});
 window.pasV=()=>{const t=Z.t;Z.h=G.heros||Z.h;Z.cmds=Z.cmds.filter(([a,f])=>{if(a<=t){f();return false}return true});Z.frame?.(t);if(Z.h.pv<60)Z.h.pv=100;G.pas(1/60);Z.t+=1/60}}'''
from plans2 import PLANS
SPECIAL={}
if __import__('os').path.exists('plans2s.py'):exec(open('plans2s.py').read())
def tourner(p,nom,mode,W,H,n=18):
    d,g_,js=PLANS[nom];g=page(p,W,H,g_);E=g.evaluate;E(OUTILS);E(SPECIAL.get(js,js));N=round(d*FPS);t0=time.time();E("()=>{Z.t=0;Z.js.length=0}");R=[]
    if mode=='film':
        f=f'/tmp/vt2/{nom}.part.mp4';ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','mjpeg','-framerate',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-video_track_timescale','15360',f],stdin=subprocess.PIPE)
    pas=max(1,N//n)
    for i in range(N):
        E('()=>{pasV();pasV()}')
        if mode=='film':E('G.rendre()');ff.stdin.write(g.screenshot(type='jpeg',quality=95,timeout=180000))
        elif i%pas==0:
            E('G.rendre()');q=essai.vue(g,'');essai.ImageDraw.Draw(q).text((4,2),f'{nom} {i/FPS:.2f}',fill='yellow');R.append(q)
    if mode=='film':
        ff.stdin.close();assert ff.wait()==0;os.rename(f,f'/tmp/vt2/{nom}.mp4')
    else:essai.planche(R[:n],6,f'out/vu_{nom}.jpg')
    json.dump([E('Z.js'),E('Z.h.nom')],open(f'/tmp/vt2/{nom}.json','w'));print(nom,N,'images',round(time.time()-t0,1),'s',g.err,flush=True);g.context.browser.close()
def stills(p,nom,T):
    d,g_,js=PLANS[nom];g=page(p,1920,1080,g_);E=g.evaluate;E(OUTILS);E(SPECIAL.get(js,js));E("()=>{Z.t=0}")
    for i in range(round(d*FPS)):
        E('()=>{pasV();pasV()}')
        if any(abs(i/FPS-t)<.017 for t in T):E('G.rendre()');g.screenshot(path=f'out/st_{nom}_{i:03d}.jpg',type='jpeg',quality=88)
    print(nom,g.err);g.context.browser.close()
if __name__=='__main__':
    os.makedirs('/tmp/vt2',exist_ok=True);m=sys.argv[1];W,H=(1920,1080) if m=='film' else (640,360)
    with sync_playwright() as p:
        if m=='stills':stills(p,sys.argv[2],[float(x) for x in sys.argv[3:]]);sys.exit()
        for n in sys.argv[2:] or PLANS:
            if m=='film' and os.path.exists(f'/tmp/vt2/{n}.mp4'):continue
            tourner(p,n,m,W,H)
