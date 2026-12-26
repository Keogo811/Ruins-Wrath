# ro.py perso scene [n] : une scène du Champion en images → out/ro_<perso>_<scene>.jpg
from essai import *
a,q=sys.argv[1:3];n=int(sys.argv[3]) if len(sys.argv)>3 else 20
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');R=[]
    print(E('''async([a,q])=>{G.difficulte('normale');await G.choisir(a);G.vagueA(9);let k;for(let n=0;n<500;n++){G.heros.pv=100;G.heros.inv=9;G.pas(1/60);k=G.EN.find(q=>q.type=='champion'&&q.vivant);if(k&&k.naissance>k.dt0+.4)break}window.R=k;for(const q of G.EN)if(q!==k){q.vivant=false;q.g.visible=false}const h=G.heros;h.etat='libre';h.act=null;return[k.etat,G.J.sc.lancer('roi',k,{nom:q}),G.J.sc.en?.dur]}''',[a,q]));D=E('G.J.sc.en.dur')*1.22
    for i in range(n):
        E('s=>{const N=Math.max(1,Math.round(s*60));for(let i=0;i<N;i++)G.pas(1/60)}',D/n);E('G.rendre()');R.append(vue(g,E("(G.J.sc.en?.t??-1).toFixed(2)")))
    planche(R,4,f'out/ro_{a}_{q}.jpg');print(E('[G.heros.etat,R.etat,G.heros.pv]'),g.err)
