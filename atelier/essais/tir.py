import sys,json,threading,http.server,functools
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
def tir(jobs):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_page(viewport={'width':600,'height':600})
        g.on('console',lambda m:print(m.text[:700]) if 'GL Driver' not in m.text else 0);g.on('pageerror',lambda e:print('ERR',e));g.goto(f'http://127.0.0.1:{sv.server_port}/vue.html');g.wait_for_function('window.ok')
        import base64
        for out,url,views,W,HH,pose in jobs:
            open(out,'wb').write(base64.b64decode(g.evaluate("async([u,v,w,h,p])=>{await shot(u,v,w,h,p);return document.getElementById('c').toDataURL('image/jpeg',.92).split(',')[1]}",[url,views,W,HH,pose])))
FULL=[[0,.95,5.2],[.75,.95,5.2],[1.57,.95,5.2],[3.14,.95,5.2]]
if __name__=='__main__':tir([[f'out/{n}.jpg',f'out/{n}.glb',FULL,460,900,None] for n in sys.argv[1:]])
