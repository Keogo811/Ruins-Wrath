# entrées et vies perdues, telles que le joueur les voit : cin.py codes decor sortie [hero]
from essai import *
codes,dec,out=sys.argv[1],sys.argv[2],sys.argv[3];her=sys.argv[4] if len(sys.argv)>4 else 'brother'
with sync_playwright() as p:
    g=ouvrir(p,her,480,270);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}')
    for c in codes:
        R=[]
        E("""async([h,c,d])=>{G.decor(d);await G.choisir(h,c);G.pauser();G.reprendre()}""",[her,c,dec])
        for k in range(100):
            if E("()=>{av(.05);return !!G.J.entree}"):break
        E("av(.1)")
        for i in range(24):
            if not E("()=>!!G.J.entree"):break
            R.append(vue(g,f'{c} {i*.4+.1:.1f}'));E("av(.4)")
        n=len(R)
        for j in range(4):R.append(vue(g,f'{c} jeu'));E("av(.3)")
        # il perd une vie
        E("""()=>{const k=G.EN.find(q=>q.vivant&&q.tp);window.K_=k;G.heros.pv=100;k.etat='eveil';k.t=0;k.pe_=k.cri_=0;k.IM=[];av(.1)}""")
        for i in range(10):R.append(vue(g,f'{c} vie {i*.3:.1f}'));E("()=>{G.heros.pv=100;av(.3)}")
        planche(R,6,f'out/{out}_{c}.jpg');print(c,n,g.err[:3])
    g.context.browser.close()
