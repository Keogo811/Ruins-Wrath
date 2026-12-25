# be.py combattant dif reussite graine : un joueur qui maîtrise les règles, contre une vague précise. Durée, vie perdue, coups reçus.
from essai import *
import json
n,dif,ref=sys.argv[1],sys.argv[2],float(sys.argv[3]);V=[int(x) for x in sys.argv[4].split(',')];rep=int(sys.argv[5]) if len(sys.argv)>5 else 3
with sync_playwright() as p:
    g=ouvrir(p,n,700,450);E=g.evaluate
    E('''()=>{window.duel=(dif,ref,v,T)=>{G.difficulte(dif);G.J.maitriser?.(null);G.J.mait=window.MT||0;G.J.maitriser?.(.01);const h=G.heros,J=G.J;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}J.proj.vider();J.foule?.vider();J.maree.O=[];J.effroi=0;J.terr=0;h.raz();h.pos.set(0,0,-8);G.vagueA(v);let t=0,cl=0,vu=new Map(),perte=0,coups=0,pv=100,par=0,esq=0,mort=0,deb=0,ex=0,et='';
      while(t<T){G.pas(1/60);t+=1/60;if(h.pv<pv-.5){perte+=pv-h.pv;coups++}if(h.pv<=0||!h.vivant){mort++;J.sc.finMort();h.vivant=true;h.etat='libre';h.pv=100}pv=h.pv;if(h.etat=='exec'&&et!='exec')ex++;et=h.etat;const L=G.EN.filter(q=>q.vivant);if(L.length)deb=1;if(deb&&(!L.length||G.bilan().vague!=v+1))break;
       let b=null,bd=99;for(const q of L){if(q.absente&&q.type!='maree')continue;const r=q.menace;if(r!==null&&r<q.fen&&!vu.get(q)){vu.set(q,1);if(Math.random()<ref)q.reac=t+.16+Math.random()*.10}if(r===null||r>q.fen)vu.delete(q);if(q.reac&&t>q.reac){q.reac=0;if(q.menace!==null){if(q.rouge||Math.random()<.25){cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});esq++}else{h.tclic=-9;cmd('coup');par++}cl=.30}}
        let d=Math.hypot(q.pos.x-h.pos.x,q.pos.z-h.pos.z)-(q.rayon||0);if(q.type=='maree')d=99;if(d<bd){bd=d;b=q}}
       if(!b&&J.maree.vivant)for(const o of J.maree.O){const d=Math.hypot(o.x-h.pos.x,o.z-h.pos.z);if(d<bd){bd=d;b={pos:{x:o.x,z:o.z}}}}
       G.e.bas.clear();if(b){J.camCap=Math.atan2(b.pos.x-h.pos.x,b.pos.z-h.pos.z);if(bd>1.8){G.e.bas.add('KeyW');if(bd>5)G.e.bas.add('ShiftLeft')}}cl-=1/60;const pr=L.some(q=>q.menace!==null&&q.menace<q.fen+.25);if(cl<0&&(bd<4||h.contre>0)&&(!pr||h.contre>0)){cmd(J.faible(h.pos)||h.fureur>=99?'special':'coup');cl=.27}}
      return{fin:t>=T?JSON.stringify(G.EN.filter(q=>q.vivant).map(q=>[q.type,q.etat,q.absente,+q.peur.toFixed(1),q.pos.toArray().map(x=>+x.toFixed(1)).join(),q.tours,q.trem?.toFixed(1)]))+' heros '+h.pos.toArray().map(x=>+x.toFixed(1))+h.etat+(h.mur?.q||''):'',mt:+J.mait.toFixed(1),t:+t.toFixed(1),perte:Math.round(perte),coups,mort,par,esq,ex,reste:G.EN.filter(q=>q.vivant).length}}}''')
    import os
    E('m=>window.MT=m',float(os.environ.get('MT','0')))
    for v in V:
        R=[E('([d,r,v])=>duel(d,r,v,150)',[dif,ref,v]) for _ in range(rep)]
        print(n[:2],dif,ref,'vague',v+1,*[f"{r['t']}s -{r['perte']}pv {r['coups']}coups {r['mort']}m {r['ex']}ex r{r['reste']} m{r['mt']} {r['fin']}" for r in R],sep=' | ',flush=True)
    print(g.err)
