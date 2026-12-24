# leçons : images des consignes, dans l'ordre, sans rien jouer d'autre que ce qu'elles demandent
from rq import *
import sys
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;R=[];V=lambda t:(E("document.getAnimations().forEach(a=>{try{a.finish()}catch{}})"),g.wait_for_timeout(220),R.append(vue(g,t)))
    C=lambda:E("G.recit.c&&G.recit.c.id")
    E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)');E('G.recit.titre=false')
    def pas(n,f,arr,mx=900):
        for i in range(mx):
            E('()=>{const h=G.heros,R=G.recit,B=G.e.bas;B.clear();%s;G.pas(1/60)}'%f)
            if E('()=>{const h=G.heros,R=G.recit;return !!(%s)}'%arr):V(n+' '+str(C()));return i
        V(n+' JAMAIS '+str(C()));print('jamais',n,E('[G.recit.etape,G.recit.E[G.recit.i].a,G.heros.pos.toArray(),G.heros.etat,G.recit.c]'))
    W="B.add('KeyW')";S=W+";B.add('ShiftLeft')";N="0"
    for a in sys.argv[1:]:
        if a=='passage':
            aller(E,'passage');pas('pare',W,"R.att=='pare'");E('av(1.5)');E("cmd('coup')");E('av(.25)');V('parade');E('av(3)')
            pas('pare 2',N,"R.att=='pare'");E("cmd('coup')");E('av(2)');pas('esquive',N,"R.att=='esquive'");E("cmd('coup')");E('av(.3)');print('refus',E('G.recit.att'));E("cmd('esquive',{dir:[1,0]})");pas('contre',N,"R.att=='contre'");E("cmd('coup')");E('av(.3)');V('contré');print(E('G.recit.su'))
        if a=='place':
            aller(E,'place');pas('onde',W,"R.E[R.i].o");E('av(.15)');V('onde');pas('genou',N,"R.c?.id=='genou'&&R.E[R.i].a==2&&G.EN.some(q=>q.vivant&&q.pos.distanceTo(h.pos)<2.5)");pas('achève',"h.pv=Math.max(h.pv,30);h.inv=1;if(!bot.k||bot.k--<0){bot.k=16;cmd('coup')}","R.c?.id=='acheve'");E("cmd('special')");pas('vie',N,"h.pv>70");E('av(.12)');V('soin');
            E('jouer(45)');V('plus tard');E('()=>{G.recit.E[G.recit.i].a=6;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.fige=null}G.recit.te=20}');E('av(3)');V('sortie')
        if a=='pont':
            aller(E,'pont');E('av(1.6)');V('saute');E('()=>{G.heros.pos.set(.8,0,122.5)}');E('av(2)');V('mur');
            for z in(128.5,150.5,158,166):
                for i in range(900):
                    E('jouer(1/60)')
                    if E('z=>G.heros.pos.z>z',z):V('z %d'%z);break
        if a=='parvis':
            aller(E,'parvis');E('av(2.4)');V('géant');pas('épaules',"jouer(1/60)","h.juche&&h.juche.t>h.juche.T+.1");pas('secoue',"jouer(1/60)","R.att=='secoue'");pas('fin',"jouer(1/60)","G.recit.E[G.recit.i].q.etat=='faible'",4000)
    planche(R,3,'out/rw.jpg');print(g.err,E('G.recit.fl.etat()'))
