# campagne : python cp1.py etape durée pas [colonnes] ; saute au début de l'étape et prend une image tous les `pas`
from essai import *
nom=sys.argv[1];D=float(sys.argv[2]);P=float(sys.argv[3]);DEB=float(sys.argv[5]) if len(sys.argv)>5 else 0;C=int(sys.argv[4]) if len(sys.argv)>4 else 6
with sync_playwright() as p:
    g=recit(p,int(sys.argv[6]) if len(sys.argv)>6 else 480,int(int(sys.argv[6])*9/16) if len(sys.argv)>6 else 270);E=g.evaluate;R=[]
    E("async n=>{[...document.querySelectorAll('#chaps button')].find(b=>b.dataset.c=='bete').dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",nom)
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(900);print('prêt',E("G.recit.etape"),g.err)
    t=0;E('s=>av(s)',DEB)
    while t<D:
        E('s=>av(s)',P);t+=P;g.wait_for_timeout(60)
        x=E("[G.recit.etape,G.recit.cine?G.recit.cine.i+':'+G.recit.cine.t.toFixed(1):G.recit.auto?'auto':'-',Math.round(G.heros.pv),G.EN.filter(q=>q.vivant).length]");R.append(vue(g,' '.join(map(str,x))))
        if len(g.err)>2:break
    print(x,g.err[:3]);planche(R,C,'out/cp.jpg');g.context.browser.close()
