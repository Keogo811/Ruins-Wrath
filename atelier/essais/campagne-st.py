# planche d'images de la campagne et page d'accueil
from essai import *
L=[('navire',5.2),('navire',9.6),('fete',14.5),('ciel',4.6),('ciel',13.2),('rocher',14.5),('rocher',27.6),('face',21.0),('b4c',5.6)]
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;R=[];g.screenshot(path='out/accueil.png')
    E("()=>document.querySelector('#chaps button[data-c=bete]').click()");g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(500)
    def im():
        i=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=93)));return i.crop((0,72,1280,648)).resize((960,432),Image.LANCZOS)
    for n,t in L:
        E("n=>{G.recit.cine=null;G.recit.auto=null;G.recit.apres=[];G.recit.aller(n,true)}",n);g.wait_for_timeout(1200)
        E("t=>av(t)",t);E('G.rendre()');R.append(im())
    o=Image.new('RGB',(960*3+16,432*3+16));
    for i,q in enumerate(R):o.paste(q,((i%3)*968,(i//3)*440))
    o.save('out/campagne.jpg',quality=90);print(g.err)
