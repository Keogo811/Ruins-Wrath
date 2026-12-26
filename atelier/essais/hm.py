# les Mains en duel : python hm.py "js" n pas [heros]
from essai import *
with sync_playwright() as p:
    he=sys.argv[4] if len(sys.argv)>4 else 'brother';g=ouvrir(p,he,640,360);E=g.evaluate;R=[]
    E("""async h=>{await G.choisir(h,'H');G.pauser();G.reprendre();document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden')}""",he)
    for k in range(60):
        if E("()=>{av(.1);return !!G.J.entree}"):break
    E("js=>{window.F_=new Function('c','h','J','G',js)(G.J.chefMains,G.heros,G.J,G)}",sys.argv[1])
    for i in range(int(sys.argv[2])):R.append(vue(g,f"{i} "+str(E("(()=>{const c=G.J.chefMains;return [c.ph,c.duo?.q||'',c.duo?.t.toFixed(2)||'',c.a.etat,c.b.etat,Math.round(c.a.pv),Math.round(c.b.pv)].join(' ')})()"))));E("s=>{G.heros.pv=100;av(s);window.F_?.()}",float(sys.argv[3]))
    planche(R,4,'out/hm.jpg');print(g.err[:3]);g.context.browser.close()
