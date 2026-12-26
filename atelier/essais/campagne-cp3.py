# campagne jouée par le robot : python cp3.py etape réflexe pas max [arrêt]
from rj import *
nom=sys.argv[1];r=float(sys.argv[2]);pas=float(sys.argv[3]);mx=int(sys.argv[4]);stop=sys.argv[5] if len(sys.argv)>5 else ''
B=BOT.replace("if(e=='pont'){tx=z<","if(R.libre){const u=R.E[R.i].but;tx=u?u[0]:0;tz=u?u[1]-3:z}if(e=='pont'){tx=z<").replace("if(m&&h.pos.z>27)","if(m)").replace("if(R.cine){if(R.etape==","if(!R.cine&&G.EN.some(q=>q.vivant&&q.type=='maree')&&b.obei<0&&h.vivant){b.obei=.8;cmd('esquive',{dir:[Math.random()<.5?1:-1,1]})}\n  if(R.cine){if(R.etape==")
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    E("async n=>{[...document.querySelectorAll('#chaps button')].find(b=>b.dataset.c=='bete').dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",nom)
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(900);E(B);E('r=>{bot.r=r;bot.ms=[]}',r)
    for i in range(mx):
        x=E("s=>{const a=performance.now();const x=jouer(s);x.push(G.J.civils.vivants.length,document.getElementById('compte')?.textContent||'');return x}",pas);g.wait_for_timeout(120)
        if len(R)<42:R.append(vue(g,' '.join(map(str,x))))
        if x[0] in('finc',stop) or len(g.err)>2:break
    print(x,E('JSON.stringify([bot.lg,G.recit.morts,G.cam&&G.ren?.info?.render.calls])'),g.err[:4]);planche(R,7,'out/cp3.jpg');g.context.browser.close()
