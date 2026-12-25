# tz.py : images des nouveautés. chute, dévier, vague d'épée, vies, marée, phalange, dorés
from essai import *
n=sys.argv[1];Q=sys.argv[2].split(',')
with sync_playwright() as p:
    g=ouvrir(p,n,860,484);E=g.evaluate;g.add_style_tag(content='#pause,#annonce{display:none!important}')
    E("()=>{G.J.film=1;window.net=(d='nef')=>{G.decor(d);for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.foule.vider();G.J.maree.O=[];const h=G.heros;h.raz();G.J.mcx.vider();h.pos.set(0,0,-5);h.cap=0;G.J.camCap=0;h.pv=100}}")
    def suite(nom,k,dt,js='',h='G.heros.pv=100'):
        R=[]
        for i in range(k):E("([a,b])=>{const n=Math.round(a*60);for(let i=0;i<n;i++){eval(b);G.pas(1/60)}}",[dt,h]);E('G.rendre()');R.append(vue(g,nom+(' '+str(E(js)) if js else '')))
        return R
    R=[]
    if 'chute' in Q:
        E("()=>{net('lycoris');cmd('saut')}");R+=suite('saut',2,.2);E("cmd('saut')");R+=suite('chute',10,.18,"G.heros.vy.toFixed(1)+' '+G.heros.pos.y.toFixed(1)")
    if 'onde' in Q:
        E("()=>{net('nef');const K=G.troupe.k[0];window.K=K;K.J=G.J;K.naitre(0,5);K.vivant=true;K.naissance=99;K.dt0=0;K.sceau=1;K.cap=Math.PI;K.etat='marche';K.att=9;av(.3);K.lancer_(G.J,'onde',.1);K.file=['onde2']}");R+=suite('onde',12,.12,"K.etat+' '+K.ondes.length+' m'+(K.menace??'-').toString().slice(0,4)+' '+K.rouge","G.heros.inv=1")
    if 'vie' in Q:
        E("()=>{net('nef');const K=G.troupe.k[0];window.K=K;K.J=G.J;K.naitre(0,-3.2);K.vivant=true;K.naissance=99;K.dt0=0;K.cap=Math.PI;K.etat='marche';K.att=9;av(.2);K.briser(G.J);av(.4);cmd('special')}");R+=suite('vie',18,.16,"K.etat+' s'+K.sceau+' '+G.heros.etat")
    if 'rouge' in Q:
        E("()=>{net('nef');const K=G.troupe.k[0];window.K=K;G.J.dif.peril=1;K.J=G.J;K.naitre(0,0.5);K.vivant=true;K.naissance=99;K.dt0=0;K.cap=Math.PI;K.etat='marche';K.att=9;av(.2);K.lancer_(G.J,'estoc',.1)}");R+=suite('rouge',6,.10,"K.rouge","G.heros.inv=1")
    if 'dore' in Q:
        E("()=>{net('rempart');for(const[c,x]of[['s',-1.4],['f',0.2],['t',1.8]]){const q=G.naitre(c,x,0,false);q.naissance=9;q.att=9;q.dorer(G.J)}G.naitre('s',3.2,0,false).naissance=9;av(.2)}");R+=suite('doré',3,.3,'','for(const q of G.EN)q.att=9')
        E("()=>{const q=G.EN.find(q=>q.sceau);window.D=q;G.heros.pos.set(q.pos.x,0,q.pos.z-1.6);q.etat='faible';q.faible=5;q.pv=10;cmd('special')}");R+=suite('doré',9,.14,"D.sceau+' '+D.etat+' '+D.vivant",'for(const q of G.EN)q.att=9')
    if 'mar' in Q:
        E("()=>{net('rivage');G.heros.pos.set(0,0,0);G.J.maree.naitre(180);av(3.5)}");R+=suite('meutes',9,.22,"'m'+G.J.maree.M_.map(m=>m.r.toFixed(2))+' acc '+G.J.maree.O.filter(o=>o.s==4).length+' '+G.J.maree.O.length","G.heros.pv=100;G.heros.inv=1")
        E("()=>{const m=G.J.maree;m.lacherMeute();m.tm=9;m.tv=0;m.lever(G.J,G.heros,1)}");R+=suite('vague',9,.24,"(G.J.maree.vague?'V '+G.J.maree.rv.toFixed(2):'')+' '+G.J.maree.rouge","G.J.maree.tm=9;G.heros.inv=1")
        E("()=>{const m=G.J.maree;m.res=0;m.vague=null;for(const o of m.O)o.s=0;m.O.length=30;}");R+=suite('mère',9,.30,"G.J.maree.mere?Math.round(G.J.maree.mere.pv)+G.J.maree.mere.mo:''","G.heros.inv=1")
    if 'vag' in Q:
        E("()=>{net('rivage');G.heros.pos.set(0,0,0);G.J.maree.naitre(180);av(3.5);const m=G.J.maree;m.lacherMeute();m.tm=9;G.J.vue=0;m.lever(G.J,G.heros,1)}");R+=suite('vague',9,.22,"(G.J.maree.vague?'V '+G.J.maree.rv.toFixed(2):'')+' '+G.J.maree.rouge","G.J.maree.tm=9;G.heros.inv=1")
    if 'phal' in Q:
        E("()=>{net('rempart');G.vagueA(4);const P=new (G.J.foule.P0||Object);}") if 0 else None
        E("()=>{net('rempart');G.J.film=0;G.vagueA(4);av(.1);G.J.film=1;const P=G.J.foule.troupes[0];window.P=P;av(1.6);P.c.set(0,0,-1.5);P.cap=Math.PI;G.heros.pos.set(0,0,-5);G.J.camCap=0;for(const p of P.M){const q=P.place(p);p.pos.copy(q)}P.att=0}");R+=suite('volée',10,.14,"P.etat+' v'+P.volee","G.heros.inv=1")
        E("()=>{P.etat='marche';P.att=9;P.jav=0;P.c.set(0,0,4);P.cap=Math.PI;for(const p of P.M)p.pos.copy(P.place(p));G.heros.pos.set(0,0,-5)}");R+=suite('javelot',6,.10,"P.M.filter(p=>p.arr>0).length","G.heros.inv=1;P.att=9")
        E("()=>{P.haut=null;P.th=0;G.heros.pos.set(P.c.x,3.6,P.c.z+1.2);G.heros.air=true;G.heros.vy=0;G.heros.sauts=2}");R+=suite('hérisson',8,.09,"!!P.haut+' '+G.heros.pos.y.toFixed(1)","G.heros.inv=1;P.att=9")
        E("()=>{P.att=9;P.tface=0;P.cface=0;G.heros.pos.set(P.c.x+5,0,P.c.z+1);G.J.camCap=-Math.PI/2}");R+=suite('flanc',9,.24,"P.cols+' '+P.cap.toFixed(1)","G.heros.inv=1;P.att=9")
    planche(R,6,f'out/tz_{n}.jpg');print(len(R),g.err)
