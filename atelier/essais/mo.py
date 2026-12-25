# mo.py moi contre [décor] : attrape les moments clés d'un duel (mur, rouge, attitude, choc)
from essai import *
a,b=sys.argv[1:3];dec=sys.argv[3] if len(sys.argv)>3 else None
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async([a,b,d])=>{G.difficulte('normale');if(d)G.decor(d);await G.choisir(a,b);window.R=G.troupe.x[0]}",[a,b,dec]);R=[]
    E('()=>{let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin()}')
    for q in ['R.etat=="mural"','R.emo&&R.emo.t>.2','R.rouge&&R.etat=="frappe"','R.emo&&R.emo.t>.2']:
        for k in range(1500):
            if E('(()=>{G.pas(1/60);const H=G.heros;H.pv=Math.max(H.pv,60);return !!(%s)})()'%q):break
        else:R.append(vue(g,'rien : '+q));continue
        n=5 if 'mural' in q or 'emo' in q else 3
        for i in range(n):
            E('av(%s)'%(.05 if i==0 else .16));E('G.rendre()');R.append(vue(g,E("R.etat+' '+(R.run?.clip.titre||'')+' '+(R.emo?.c?.id||R.emo?.id||'')")))
        E('av(.8)')
    planche(R,4,f'out/mo_{a}_{b}.jpg');print(g.err)
