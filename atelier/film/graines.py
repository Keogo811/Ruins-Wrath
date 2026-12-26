import sys;sys.argv=['x','apercu'];exec(open('vt2.py').read().split("if __name__")[0]);exec(open('plans2s.py').read())
import json
best=[]
with sync_playwright() as p:
    for gr in range(1,9):
        g=page(p,320,180,1);E=g.evaluate;E(OUTILS);E(JEU(gr,0));L=E("()=>{for(let i=0;i<48*60;i++){pasV();if(Z.bot.t>47||G.recit.etape!='x1')break}return[Z.bot.log,Z.bot.t,G.recit.etape]}")
        W=14*240/178;P=dict(par=2.2,mort=1.2,exec=2.5,relais=2,touche=-4)
        for t in [x*.5 for x in range(2,int(max(0,(L[1]-W-.5)*2)))]:
            q=[(a-t,n) for a,n in L[0] if t<=a<t+W];s=sum(P[n] for a,n in q);gaps=max([b[0]-a[0] for a,b in zip([(0,'')]+q,q+[(W,'')])]+[0]);best.append((round(s-max(0,gaps-2.5)*3,1),gr,t,{n:sum(1 for a in q if a[1]==n) for n in P}))
        print(gr,L[1:],max([b for b in best if b[1]==gr] or [0]),g.err[:1],flush=True);g.context.browser.close()
best.sort(key=lambda b:-b[0]);print(best[:5]);json.dump(best[0][1:3],open('/tmp/jeu.json','w'))
