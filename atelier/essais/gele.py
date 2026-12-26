# cherche les blocages et les à-coups contre les Mains : python gele.py graine secondes
from essai import *
src=open('cp7.py').read();B=src[src.index("B='''")+5:src.index("'''\nwith")].replace('\\\\d','\\d')
gr=int(sys.argv[1]);D_=float(sys.argv[2])
with sync_playwright() as p:
    g=recit(p,320,180);E=g.evaluate
    E("()=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c='x2';b.click()}")
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=300000,polling=300);g.wait_for_timeout(1200);E(B,[float(sys.argv[3]) if len(sys.argv)>3 else .93,'brother'])
    E("s=>{let a=s*7919+17;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}",gr)
    E("""()=>{window.FR={lent:[],ex:0,rien:0,imm:0,log:[],p0:null};const P0=G.pas;G.pas=dt=>{const a=performance.now();P0(dt);const d=performance.now()-a;if(d>120)FR.lent.push([+bot.t.toFixed(1),Math.round(d)]);const h=G.heros;FR.ex=h.etat=='exec'?FR.ex+dt:0;const V_=(G.J.mains||[]).filter(q=>q.vivant);FR.rien=V_.length?0:FR.rien+dt;if(FR.ex>6&&!FR.dit){FR.dit=1;FR.log.push(['EXEC',bot.t,h.ex?.t,h.ex?.e?.type,h.nom,h.ex?.e?.scene])}if(FR.rien>9&&!FR.dit&&G.recit.etape=='x2'){FR.dit=1;FR.log.push(['RIEN',bot.t,h.etat])}}}""")
    for i in range(int(D_/3)):
        x=E("s=>{return jouer(s)}",3);g.wait_for_timeout(60)
        if i%8==0:print(x[:7],E("[G.recit.boss?.sceau,(G.J.mains||[]).map(q=>[q.vivant,q.etat,Math.round(q.pv),q.finie,q.scene,q.faible|0,q.t|0,q.pos.x|0,q.pos.z|0].join()).join('|')]"),flush=True)
        if x[0]!='x2' or g.err or E("FR.log.length"):break
    print('FIN',x,E("JSON.stringify(FR)")[:900],g.err[:3]);g.context.browser.close()
