# scènes de duel dans la campagne : python sd.py d1|boss
from essai import *
et=sys.argv[1]
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",et)
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&(G.recit.etape!='d1c')",timeout=200000,polling=300);g.wait_for_timeout(2500)
    E("()=>{for(let i=0;i<150;i++)G.pas(1/60);G.J.heros.inv=1e9;G.J.P.subi=0}")
    for r in range(4 if et=='d1' else 2):
        x=E("""()=>{const k=G.EN.find(q=>q.vivant&&(q.type=='rival'||q.type=='champion'));if(!k)return 'plus';window.K=k;k.pv=1;if(k.type=='rival'){if(k.sceau>0)k.mourir(G.J,G.heros.avant(G.heros.pos.clone()),null);else k.pv=k.pv0*.3}for(let i=0;i<900&&!G.J.sc.en&&k.vivant;i++){if(k.type!='rival'&&i%30==0&&k.etat!='eveil')k.blesser(400,'torse',[0,1,0],1,G.heros.pos.clone().set(0,0,.1),G.J);G.pas(1/60)}return [k.sceau,k.etat,G.J.sc.en?.type,G.J.sc.en?.nr,G.recit.etape].join()}""");print(x)
        for i in range(7):R.append(vue(g,x));E("()=>{for(let i=0;i<34;i++)G.pas(1/60)}")
        E("()=>{for(let i=0;i<500&&G.J.sc.en;i++)G.pas(1/60)}")
    print(E("G.recit.etape"),g.err[:3]);planche(R,7,'out/sd.jpg');g.context.browser.close()
