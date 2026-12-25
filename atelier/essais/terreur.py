# terreur.py perso décor : la Terreur vue du joueur → out/te_<perso>.jpg
from essai import *
a=sys.argv[1];dec=sys.argv[2] if len(sys.argv)>2 else 'lycoris'
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async([a,d])=>{G.difficulte('normale');G.decor(d);await G.choisir(a)}",[a,dec]);R=[]
    E('()=>{for(let i=0;i<460;i++){G.heros.pv=100;G.pas(1/60)}G.J.terrifier()}')
    for i in range(12):
        E('''i=>{const h=G.heros;h.pv=100;h.inv=9;for(let k=0;k<(i?22:14);k++){if(i>2&&h.etat=='libre'&&k%8==0){h.tampon=.3;h.frapper?.(0,G.J)}G.pas(1/60)}G.rendre()}''',i);R.append(vue(g,E("G.J.tterr.toFixed(1)+' '+G.heros.etat+' k'+G.J.pres.k.toFixed(2)")))
    planche(R,3,f'out/te_{a}.jpg');print(g.err)
