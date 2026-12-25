# to.py : ce qui s'emboîte dans chaque décor (plateformes, colonnes, murs, bancs, objets) et surfaces au même niveau
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',700,450)
    for d in['lycoris','rempart','nef','rivage','ruines']:
        print(d,g.evaluate('''d=>{const m=G.bati(d),B=m.boites,C=m.colonnes,o=[],n=b=>(b.mur?'mur':b.pv?'banc':'plat')+' '+[(b.x0+b.x1)/2,(b.z0+b.z1)/2].map(x=>x.toFixed(1))+' h'+b.h;for(let i=0;i<B.length;i++)for(let j=0;j<i;j++){const a=B[i],b=B[j],x=Math.min(a.x1,b.x1)-Math.max(a.x0,b.x0),z=Math.min(a.z1,b.z1)-Math.max(a.z0,b.z0);if(x>.02&&z>.02)o.push(n(a)+' / '+n(b)+' '+x.toFixed(1)+'x'+z.toFixed(1))}
          for(const c of C)for(const b of B){const x=Math.max(b.x0,Math.min(b.x1,c.x))-c.x,z=Math.max(b.z0,Math.min(b.z1,c.z))-c.z;if(Math.hypot(x,z)<c.r+.12)o.push('colonne '+c.x+','+c.z+' / '+n(b))}
          for(let i=0;i<C.length;i++)for(let j=0;j<i;j++)if(Math.hypot(C[i].x-C[j].x,C[i].z-C[j].z)<C[i].r+C[j].r+.3)o.push('colonnes '+C[i].x+','+C[i].z);return'\\n  '+o.join('\\n  ')}''',d))
