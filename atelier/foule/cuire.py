import sys;sys.path.insert(0,'/home/claude/perso')
from essai import *
import json
with sync_playwright() as p:
    g=ouvrir(p,'brother',700,450);r=g.evaluate("import('/foule/cuire.js').then(m=>m.cuire(G))");json.dump(r,open('/home/claude/perso/foule/brut.json','w'));print(g.err,len(r['R']))
