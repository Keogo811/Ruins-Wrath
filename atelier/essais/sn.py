# sn.py moi contre quoi [décor] [n] : une scène de duel en images. quoi = verrou | echange | defaite | victoire | mort (arène)
from essai import *
import json
a,b,q=sys.argv[1:4];dec=sys.argv[4] if len(sys.argv)>4 else 'lycoris';n=int(sys.argv[5]) if len(sys.argv)>5 else 20
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async([a,b,d])=>{G.difficulte('normale');G.decor(d);if(b=='-')await G.choisir(a);else{await G.choisir(a,b);window.R=G.troupe.x[0]}}",[a,b,dec]);R=[]
    if b!='-':
        E('()=>{let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();G.J.film=0;for(let i=0;i<40;i++){G.heros.pv=100;G.pas(1/60)}}')
    else:E('()=>{for(let i=0;i<500;i++){G.heros.pv=100;G.pas(1/60)}}')
    if q.startswith('melee'):
        S_=json.loads(sys.argv[6]) if len(sys.argv)>6 else None;print('lancé',E('''([q,s])=>{const h=G.heros;h.etat='libre';h.pv=100;const ok=G.J.sc.lancer('melee',R,{bref:q=='melee2',...(q=='meleek'?{premier:G.heros.nom=='kitsune'?0:1,n:3}:{}),...(s?{suites:s,n:s.length}:{})});return ok&&G.J.sc.en.P.map(x=>x.x+':'+x.S.join('+')).join(' | ')+' '+G.J.sc.en.dur.toFixed(2)}''',[q,S_]));D=E('G.J.sc.en.dur')*1.3
    elif q in('eclair','bombe'):
        print('lancé',E('''q=>{const h=G.heros;h.etat='libre';h.act=null;h.pv=100;const ok=q=='eclair'?G.J.sc.lancer('eclair',R):G.J.sc.lancer('melee',R,{bombe:window.BB||true,n:3,premier:R.nom=='cuman'?1:0});return ok&&G.J.sc.en.P.map(x=>x.x+':'+(x.S||[]).join('+')).join(' | ')+' '+G.J.sc.en.dur.toFixed(2)}''',q));D=E('G.J.sc.en.dur')*1.32
    elif q in('verrou','echange'):
        print('lancé',E("q=>{const h=G.heros;h.etat='libre';h.pv=100;return G.J.sc.lancer(q,R)}",q));D={'verrou':2.72,'echange':3.92}[q]+.3
    elif q=='defaite':E('f=>{G.J.sc.force=f}',sys.argv[6] if len(sys.argv)>6 else None);E("()=>{const h=G.heros;if(G.J.sc.en)G.J.sc.fin();h.etat='libre';h.act=null;h.garde=null;h.inv=0;h.tesq=9;h.tsaut=9;h.pv=1;h.pos.set(R.pos.x+Math.sin(R.cap)*1.6,0,R.pos.z+Math.cos(R.cap)*1.6);R.etat='marche';R.pos.y=R.hy=0;G.J.subir(R,{l:1,port:3,sur:true,deg:30,recul:.3,dir:R.avant()})}");D=6.6
    elif q=='victoire':E("()=>{const h=G.heros;R.sceau=0;R.etat='marche';h.inv=9;h.pos.set(R.pos.x+Math.sin(R.cap)*1.6,0,R.pos.z+Math.cos(R.cap)*1.6);R.pv=1;R.briser(G.J);for(let i=0;i<10;i++)G.pas(1/60);h.executer(R,G.J)}");D=6.4
    else:E("()=>{const h=G.heros,k=G.EN.find(q=>q.vivant);h.inv=0;h.tesq=9;h.tsaut=9;h.pv=1;G.J.subir(k,{l:1,port:3,sur:true,deg:30,recul:.3,dir:k.avant()})}");D=3.9
    for i in range(n):
        E('s=>{const N=Math.max(1,Math.round(s*60));for(let i=0;i<N;i++)G.pas(1/60)}',D/n);E('G.rendre()');R.append(vue(g,E("(G.J.sc.en?.t??-1).toFixed(2)+' '+(G.J.sc.en?.ph||G.J.sc.en?.type||'')")))
    planche(R,4,f'out/sn_{a}_{b}_{q}.jpg');print(E('[G.heros.etat,G.heros.vivant,G.heros.pv,isFinite(G.heros.pos.x)]'),g.err)
