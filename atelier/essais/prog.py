# compte les programmes graphiques compilés en plein combat : python prog.py étape graine secondes [reflexe]
from essai import *
src=open('cp7.py').read();B=src[src.index("B='''")+5:src.index("'''\nwith")].replace('\\\\d','\\d')
et=sys.argv[1];gr=int(sys.argv[2]);D_=float(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch  # noqa
    import essai
    g=recit(p,160,90);E=g.evaluate
    E("n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",et)
    g.wait_for_function("n=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==n&&!G.recit.att",arg=et,timeout=300000,polling=300);g.wait_for_timeout(1500);E(B,[float(sys.argv[4]) if len(sys.argv)>4 else .93,'brother'])
    E("s=>{let a=s*7919+17;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}",gr)
    E("""()=>{const gl=document.querySelector('canvas').getContext('webgl2');window.CP=[];const l=gl.linkProgram.bind(gl);gl.linkProgram=q=>{CP.push([+bot.t.toFixed(1),G.recit.etape]);return l(q)};const d=gl.deleteProgram.bind(gl);window.DP=0;gl.deleteProgram=q=>{DP++;return d(q)};window.R0=G.m.r;const q0=R0.info.programs.map(q=>q.cacheKey);window.NV=()=>R0.info.programs.filter(q=>!q0.includes(q.cacheKey)).map(q=>q.name+':'+q.cacheKey.slice(-90)+'|'+q.cacheKey.slice(0,60).replace(/\s+/g,' '))}""")
    t=0;x=None
    while t<D_:
        x=E("s=>{G.heros.pv=Math.max(G.heros.pv,60);let x;for(let i=0;i<5;i++){x=jouer(.1);G.rendre()}return x}");t+=.5
        if t%10==0:print(t,x[:3],E('[CP.length,DP]'),flush=True)
        if x[0]!=et:break
    print('FIN',et,x[:3],'compilés',E("CP.length"),'jetés',E("DP"),E("NV()"),E("JSON.stringify(Object.entries(CP.reduce((q,c)=>(q[c[0]]=(q[c[0]]||0)+1,q),{})).slice(0,60))"),g.err[:3]);g.context.browser.close()
