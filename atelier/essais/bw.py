# robot : vagues de porcelaines et de fileuses, avec des statues ; relève les erreurs et ce qui s'est passé
from essai import *
import random
with sync_playwright() as p:
    for n in sys.argv[1:]:
        g=ouvrir(p,n,480,300);E=g.evaluate;random.seed(7);C={}
        E("()=>{window.M=[];const s=G.J.message;G.J.message=(...a)=>{M.push(a[0]);return s(...a)};window.pose_=()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null}G.J.proj.vider();G.J.foule.vider();G.J.maree.O=[];const h=G.heros;h.raz();h.pv=100;for(const[c,x,z]of[['e',3,7],['w',-4,10],['s',0,8],['s',5,5],['f',-5,6]])G.naitre(c,x,z,false)}}")
        for tour in range(4):
            E("pose_()")
            for i in range(130):
                E('''([r,d,t])=>{const h=G.heros,J=G.J;h.pv=100;let b=null,m=99;for(const q of G.EN)if(q.vivant&&!q.absente){const l=q.pos.distanceTo(h.pos);if(l<m){m=l;b=q}}if(b)J.camCap=Math.atan2(b.pos.x-h.pos.x,b.pos.z-h.pos.z);const k=J.parable(h);G.e.bas.clear();if(m>2.5)G.e.bas.add('KeyW');if(k&&r<.6)cmd('coup');else if(r<.55)cmd('coup');else if(r<.62)cmd('special');else if(r<.68)cmd('esquive',{dir:[d,0]});G.e.tir=t;av(.2)}''',[random.random(),random.choice([-1,1]),random.random()<.15])
                nan=E("()=>G.EN.some(q=>!isFinite(q.pos.x+q.pos.y+q.pos.z))||!isFinite(G.cam.position.x)")
                if nan:print('NaN');break
                if not E("()=>G.EN.some(q=>q.vivant&&!q.allie)"):break
            print(n,tour,i,E("()=>G.EN.filter(q=>q.vivant).map(q=>q.type+':'+q.etat+(q.marion?'*':'')).join(' ')+' | '+G.heros.etat"),flush=True)
        m=E("()=>M.reduce((a,x)=>(a[x]=(a[x]||0)+1,a),{})");print(m,g.err);g.context.browser.close()
