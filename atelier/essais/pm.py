# les Mains, image par image : python pm.py attaque|finir [pare]
from essai import *
Q=sys.argv[1:]
with sync_playwright() as p:
    g=recit(p,480,300);E=g.evaluate;R=[]
    E("()=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c='x2';b.click()}")
    g.wait_for_function("()=>window.G?.recit?.libre&&G.recit.actif&&G.recit.etape=='x2'&&!G.recit.att&&G.recit.boss",timeout=300000,polling=300);g.wait_for_timeout(1500)
    E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
    for q in Q:
        q,_,mode=q.partition('+')
        E('''([q,pare])=>{const J=G.J,h=G.heros,[a,b]=J.mains;for(let i=0;i<40;i++)G.pas(1/60);J.sc.en=null;h.raz();h.pos.set(0,0,-424);h.cap=Math.PI;J.camCap=Math.PI;G.recit.duo.comp.pos.set(14,0,-416);a.naitre(4,-434);b.naitre(-7,-440);a.naissance=b.naissance=9;a.att=b.att=99;window.Pare=pare;for(let i=0;i<30;i++){a.att=b.att=99;h.pos.set(0,0,-424);G.pas(1/60)}window.K0_=0;if(q=='finir'){a.pos.set(1.5,0,-428);a.plier(J);h.fureur=100;window.K0_=1}else if(q=='clap'){a.axe=b.axe=.2;a.attaquer(q);b.attaquer(q)}else a.attaquer(q)}''',[q,mode=='pare'])
        for i in range(12):
            s=E('''([i,q])=>{const J=G.J,h=G.heros,[a,b]=J.mains;for(let k=0;k<(q=='finir'?14:11);k++){a.att=b.att=99;h.pv=100;h.inv=Pare?0:h.inv;if(Pare&&a.menace!==null&&a.menace<a.fen*.55){cmd('coup');Pare=false}if(K0_&&i==2&&k==0)cmd('special');G.pas(1/60)}if(h.etat!='exec'){const c=G.cam;c.fov=50;c.position.set(9.5,3.4,-420);c.lookAt(0,1.6,-427);c.updateProjectionMatrix();c.updateMatrixWorld()}G.rendre();return q+' '+a.etat+' '+h.etat+' '+Math.round(a.pv)}''',[i,q]);R.append(vue(g,s))
        if g.err:break
    planche(R,6,'out/pm.jpg');print(g.err[:3])
