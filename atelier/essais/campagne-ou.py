from essai import *
D=float(sys.argv[1]);P=float(sys.argv[2])
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[];E("document.getElementById('zero').hidden=false;document.getElementById('zero').click()");g.wait_for_function("window.G?.recit?.actif",timeout=200000,polling=300);g.wait_for_timeout(500);t=0
    while t<D:
        E('s=>av(s)',P);t+=P;g.wait_for_timeout(60);R.append(vue(g,' '.join(map(str,E("[G.recit.etape,G.recit.cine?G.recit.cine.i+':'+G.recit.cine.t.toFixed(1):'-']")))))
        if len(g.err)>2:break
    print(g.err[:3]);planche(R,7,'out/ou.jpg')
