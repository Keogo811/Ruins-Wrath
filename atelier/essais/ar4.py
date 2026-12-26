# vagues d'arène, robot : python ar4.py heros secondes vagues...
from essai import *
src=open('bt.py').read();i=src.index('"""async([c,he,rf])=>');js=src[i+3:src.index('"""',i+3)]
js=js.replace("await G.choisir(he,c);","await G.choisir(he,null);G.difficulte('normale');").replace("c!='H'?G.troupe[c]?.[0]:","").replace("if(c=='H'){","if(1){").replace("const m=G.J.chefMains;return [B.t.toFixed(0),m.on?'on':'mort',m.ph,Math.round(m.a.pv),Math.round(m.b.pv),Math.round(G.heros.pv),B.morts,m.duo?.q].join(' ')","return [B.t.toFixed(0),G.bilan().vague,G.EN.filter(q=>q.vivant).map(q=>(q.type+':'+q.etat).slice(0,14)).slice(0,6).join(),Math.round(G.heros.pv),B.morts,JSON.stringify(G.J.style.s?.exec)].join(' ')")
he=sys.argv[1];D_=int(sys.argv[2])
with sync_playwright() as p:
    g=ouvrir(p,he,640,360);E=g.evaluate;R=[]
    E(js,['x',he,.85])
    for v in sys.argv[3:]:
        E("v=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false;q.scene=null}G.titans.ranger();G.vagueA(v)}",int(v))
        for k in range(D_//4):
            x=E("s=>jouer(s)",4);R.append(vue(g,x))
            if g.err or 'BLOQ' in x:break
        print(v,x,flush=True)
        if g.err:break
    print(E("JSON.stringify([B.dmg,B.morts,Object.keys(Object.assign({},...Object.values(JSON.parse(localStorage.rw_progres||'{}').ex||{}).map(l=>Object.fromEntries(l.map(t=>[t,1])))))])"),g.err[:3]);planche(R[-28:],4,'out/ar4.jpg');g.context.browser.close()
