from rq import *
with sync_playwright() as p:
    g=recit(p,480,300);E=g.evaluate;E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)');E('G.recit.titre=false')
    for r in(.85,0):
        aller(E,'place');E('r=>{bot.r=r;G.recit.su={}}',r)
        print(E('''()=>{const R=G.recit,L=[];let a='';for(let i=0;i<60*70&&R.etape=='place';i++){jouer(1/60);const e=R.E[R.i],s=[e.a,R.c?.id||'-',R.su.dirige||0,R.su.lie||0,G.EN.filter(q=>q.vivant).length].join('|');if(s!=a){a=s;L.push((i/60).toFixed(1)+' '+s)}}return L.slice(0,90).join('  ')}'''))
