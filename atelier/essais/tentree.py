# entrée d'un grand, image par image : en2.py code t0 n pas
from essai import *
c,t0,n,pas=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
with sync_playwright() as p:
    g=ouvrir(p,'brother',480,270);E=g.evaluate;R=[]
    E("""async c=>{await G.choisir('brother',c);G.pauser();G.reprendre();document.querySelectorAll('body>*:not(canvas):not(#titre)').forEach(o=>o.style.visibility='hidden')}""",c)
    for k in range(80):
        if E("()=>{av(.05);return !!G.J.entree}"):break
    E("s=>av(s)",t0)
    for i in range(n):R.append(vue(g,f'{c} '+str(E("(G.J.boss?.t||0).toFixed(2)"))));E("s=>av(s)",pas)
    planche(R,6,'out/en2.jpg');print(g.err[:3]);g.context.browser.close()
