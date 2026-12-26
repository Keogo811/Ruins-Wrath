# l'entrée d'un grand, telle que le joueur la voit
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,sys.argv[2] if len(sys.argv)>2 else 'brother',640,360);E=g.evaluate;R=[]
    for c in sys.argv[1]:
        E("""async c=>{await G.choisir('brother',c);G.pauser();G.reprendre();document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden')}""",c)
        for k in range(60):
            if E("()=>{av(.1);return !!G.J.entree}"):break
        for i in range(8):R.append(vue(g,f'{c} {i}'));E("av(.5)")
    planche(R,4,'out/en.jpg');print(g.err[:3]);g.context.browser.close()
