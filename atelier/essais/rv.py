# leçons : images des consignes, dans l'ordre, sans rien jouer d'autre que ce qu'elles demandent
from rq import *
import sys
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;R=[];V=lambda t:(E("document.getAnimations().forEach(a=>{try{a.finish()}catch{}})"),g.wait_for_timeout(220),R.append(vue(g,t)))
    C=lambda:E("G.recit.c&&G.recit.c.id")
    E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('av(1)')
    aller(E,'reveil','false');E('av(5.6)');V('réveil');E("cmd('coup')");
    for i in range(10):E('av(.33)');(V('exécution %.1f'%(i*.33)) if i in(2,6) else 0)
    E('av(.8)');V('marche '+str(C()));print(E('[G.J.vue,G.J.camCap,G.fl]'))
    def pas(n,f,arr,mx=900):
        for i in range(mx):
            E('()=>{const h=G.heros,R=G.recit,B=G.e.bas;B.clear();%s;G.pas(1/60)}'%f)
            if E('()=>{const h=G.heros,R=G.recit;return !!(%s)}'%arr):V(n+' '+str(C()));return i
        V(n+' JAMAIS '+str(C()));print('jamais',n,E('[G.recit.etape,G.recit.E[G.recit.i].a,G.heros.pos.toArray(),G.heros.etat,G.recit.c]'))
    W="B.add('KeyW')"
    pas('frappe',W,"R.c?.id=='frappe'");E('av(.8)')
    pas('fonce',"if(!bot.k||bot.k--<0){bot.k=20;R.c?.id=='frappe'&&cmd('coup')}","R.c?.id=='fonce'&&R.te>4&&G.EN.some(q=>q.vivant&&q.naissance>.9)");E("cmd('esquive',{dir:[0,1]})");E('av(.25)');V('charge');E('av(1)')
    pas('rue',W,"R.etape=='rue'&&R.te>1.2");pas('rattrapé',W,"h.pv<99");pas('course',W+";B.add('ShiftLeft')","h.pos.z>30")
    pas('tire',W+";B.add('ShiftLeft')","R.c?.id=='tire'")
    planche(R,3,'out/rv1.jpg');print(g.err,E('G.recit.fl.etat()'))
