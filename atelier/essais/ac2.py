# l'accueil, animé pour de vrai : python ac2.py L H [fr]
from essai import *
W_,H_=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch(args=['--no-proxy-server','--autoplay-policy=no-user-gesture-required']);g=b.new_page(viewport=dict(width=W_,height=H_));err=[]
    g.on('pageerror',lambda e:err.append(str(e)[:300]));g.on('console',lambda m:err.append(m.text[:200]) if m.type=='error' and 'ERR_' not in m.text and '404' not in m.text else 0)
    g.route(lambda u:'127.0.0.1' not in u,lambda r:r.abort());g.route('**/src/jeu.js',lambda r:r.abort())
    if 'fr' in sys.argv:g.add_init_script("localStorage.rw_lang='fr'")
    g.goto(f'http://127.0.0.1:{sv.server_port}/jeu/index.html');R=[]
    def v(n,dt=700):
        g.wait_for_timeout(dt);q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92)));q.save(f'out/a_{n}.jpg',quality=92);R.append(q)
    g.wait_for_timeout(250);v('0',10);v('1',1600);
    for i in('traverse','arene','duo'):g.hover('#'+i);v(i,1300)
    g.click('#arcs');v('c0',180);v('c1',900);g.mouse.move(W_*.70,H_*.5);v('c2',700);g.keyboard.press('ArrowRight');v('c3',600);g.keyboard.press('Escape');print(g.evaluate("document.activeElement.id+' '+$('chaps').hidden" if 0 else "document.activeElement.id+' '+document.getElementById('chaps').hidden"))
    print(g.evaluate("[...document.querySelectorAll('video')].map(v=>[v.readyState,v.currentTime.toFixed(1),v.paused,v.error?.code].join())"))
    print(g.evaluate("[...document.querySelectorAll('#menu button,#menu p,#dit')].filter(b=>{const r=b.getBoundingClientRect();return r.right>innerWidth||r.bottom>innerHeight||r.top<0}).map(b=>b.id)"),err[:5])
    planche(R,3,f'out/ac2_{W_}.jpg')
