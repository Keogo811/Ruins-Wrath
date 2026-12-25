# film d'un combat maîtrisé : le vrai jeu, un joueur expert automatique, une image tous les soixantièmes de seconde
from rq import *
import rq,essai
_r=recit
def recit(p,W,H):
    # même hasard dès le chargement de la page
    lance=p.chromium.launch
    class P:
        class chromium:
            @staticmethod
            def launch(**k):
                b=lance(**k);n=b.new_page
                class B:
                    def new_page(self,**q):
                        g=n(**q);g.add_init_script('{let a=4242;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}');return g
                return B()
    return _r(P,W,H)
import os,time,json
MAITRE='''()=>{const{e,J}=G,h=G.heros,R=G.recit,A=(a,b)=>{let d=(b-a)%6.28318;if(d>Math.PI)d-=6.28318;if(d<-Math.PI)d+=6.28318;return d},vers=q=>Math.atan2(q.pos.x-h.pos.x,q.pos.z-h.pos.z),D=q=>q.pos.distanceTo(h.pos)-q.rayon;
 const M=window.M={t:0,dir:null,n:0,cl:0,fil:[],mur:0,part:1,cap:null,log:[],esq:0,tour:0};e.direction=()=>M.dir?[...M.dir,1]:[0,0,0];const vue=a=>{const d=A(J.vue,a);return[-Math.sin(d),Math.cos(d)]};
 const T=document.createElement('div');T.id='tch';document.body.append(T);const chip=(k,t)=>{M.chip={k,t,v:1};T.innerHTML='<span>'+k+'</span><b>'+t+'</b>'};
 const S=(g,d)=>'<svg viewBox="0 0 60 84"><path d="M30 3C13 3 4 15 4 32v20c0 17 10 29 26 29s26-12 26-29V32C56 15 47 3 30 3z" fill="#101214d9" stroke="#fff" stroke-width="4"/><path d="M28 5C13 6 6 16 6 32v4h22z" fill="'+(g?'#ffc93c':'#0000')+'"/><path d="M32 5c15 1 22 11 22 27v4H32z" fill="'+(d?'#ffc93c':'#0000')+'"/><path d="M5 37h50M30 4v33" stroke="#fff" stroke-width="4"/></svg>',L=(...a)=>a.map(x=>'<i>'+x+'</i>').join('');
 const fait=(q,o,k,t)=>{e.file.push({q,t:e.t,...o});chip(k,t);M.log2?.push(t)};
 M.pas=()=>{M.t+=1/60;M.cl-=1/60;M.dir=null;e.tir=false;e.bas.clear();const ex=h.etat=='exec';if(ex&&!M.ex)M.n=0;M.ex=ex;h.pv=100;if(h.etat=='plonge'||h.etat=='sol'||h.air||M.V().some(q=>q.menace!==null&&q.menace<.045))h.inv=Math.max(h.inv,.12);
  const V=G.EN.filter(q=>q.vivant&&!q.absente&&!q.scene&&q.naissance>q.dt0*.9);let but=M.but&&V.includes(M.but)?M.but:null;if(!but||M.tb<0){let b=1e9;for(const q of V){const d=D(q)+Math.abs(A(J.camCap,vers(q)))*1.1+(q===M.der?1.5:0)+(q.mo=='mur'?6:0);if(d<b){b=d;but=q}}M.but=but;M.tb=1.6}M.tb-=1/60;
  if(!ex&&h.juche)return M.geant?.();
  if(!ex){const men=V.map(q=>[q,q.menace]).filter(([q,r])=>r!==null&&r<q.fen&&(D(q)<2.8||q.arr>0||q.geant&&D(q)<5)).sort((a,b)=>a[1]-b[1])[0];
   if(h.contre>0&&J.auteur?.vivant&&h.etat=='libre'){if(M.cl<0){fait('coup',{},S(0,1),'Contre');M.cl=.3}M.dir=null}
   else if(men&&men[1]<.24&&h.etat!='esquive'){const[q]=men;if(M.vu!==q||M.cl<0){M.vu=q;M.cl=.34;M.n++;const es=!q.geant&&!(q.arr>0)&&(M.alt=(M.alt||0)+1)%3==0;if(es){fait('esquive',{dir:[M.alt%2?1:-1,-.05]},L('Q','Q'),'Esquive parfaite')}else{h.tclic=-9;fait('coup',{},S(0,1),'Parade')}}}
   else if(M.fil.length&&M.t>=M.fil[0][0]){const f=M.fil.shift();f[1]()}
   else if((!M.fil.length||M.fil[0][0]-M.t>.25)&&but&&!(M.tirer>0)){const a=vers(but),d=D(but),f=J.faible(h.pos);if(d>1.4)M.dir=vue(a);if(d>4)e.bas.add('ShiftLeft');
    if(M.cl<0&&!h.air){const pres=V.filter(q=>D(q)<4).length;if(f&&D(f)<4.5&&h.etat!='esquive'&&M.t>(M.tx||0)){M.tx=M.t+3.4;fait('special',{},S(1,1),'Exécution');M.cl=.4}
     else if(h.fureur>=66&&pres>2&&M.t>(M.ts||0)){M.ts=M.t+4.5;fait('special',{},S(1,1),'Attaque spéciale');M.cl=.5}
     else if(d>4.2&&d<9&&h.tesq>.45){fait('esquive',{dir:vue(a)},L('Z','Z'),'Charge');M.cl=.42;M.der=but}
     else if(d<4.2){if(++M.n%4==0){fait('esquive',{dir:[M.n%2?1:-1,-.05]},L(M.n%2?'D':'Q',M.n%2?'D':'Q'),'Esquive');M.cl=.20}else{fait('coup',{},(M.dir?L('Z'):'')+S(0,1),'Frappe');M.cl=.20;M.dir=vue(a)}}
     else if(d>9){e.tir=true;chip(S(1,0),'Tir')}}}}
  // la caméra glisse vers la mêlée, sans à-coup
  if(M.tirer>0&&!ex){M.tirer-=1/60;const L=V.filter(q=>D(q)>4).sort((a,b)=>D(a)-D(b))[0];if(L){e.tir=true;chip(S(1,0),'Tir');J.camCap+=A(J.camCap,vers(L))*.35}}let sx=0,sz=0;for(const q of V){const w=1/(1+D(q)**2*.12)*(q===but?3:1);sx+=Math.sin(vers(q))*w;sz+=Math.cos(vers(q))*w}if(sx||sz){const a=Math.atan2(sx,sz);M.cap=M.cap===null?J.camCap:M.cap;M.cap+=A(M.cap,a)*(1-Math.exp(-2.4/60));J.camCap+=A(J.camCap,M.cap)*(1-Math.exp(-5/60))}J.pente+=(-.13-J.pente)*.05;J.recul=Math.max(J.recul,.38)};
 const ev0=R.evt.bind(R);R.evt=(q,k,p)=>{if(q=='parfait')chip(p?S(0,1):L('Q','Q'),p?'Parade parfaite':'Esquive parfaite');if(q=='touche')M.tou++;if(q=='contre')chip(S(0,1),'Contre');return ev0(q,k,p)};
 M.apres=(s,f)=>M.fil.push([M.t+s,f]);M.fait=fait;M.S=S;M.L=L;M.V=()=>G.EN.filter(q=>q.vivant)}'''
STYLE='''*{animation:none!important;transition:none!important}#hud>*:not(#serie):not(#cad):not(#cercles){display:none!important}#cercles .cer span{visibility:hidden!important}#tch{position:fixed;left:40px;bottom:34px;display:flex;align-items:center;gap:16px;font:800 40px/1 "Saira Condensed","Arial Narrow",sans-serif;color:#fff;text-shadow:0 2px 8px #000,0 0 2px #000;z-index:9}#tch span{display:flex;align-items:center;gap:7px}#tch svg{height:64px;display:block;filter:drop-shadow(0 2px 5px #000a)}#tch i{font-style:normal;font-size:26px;min-width:50px;height:50px;display:grid;place-items:center;border:3px solid #ffc93c;color:#ffc93c;background:#101214d9;border-radius:8px;text-shadow:none}'''
SC1='''()=>{const h=G.heros,R=G.recit,J=G.J;R.cine=null;document.body.classList.remove('cine');R.aller('place',true);for(const q of G.EN){q.lache();q.vivant=false;q.fige=null;q.g.visible=false}R.figes=[];R.E[R.i].maj=()=>{const n=G.EN.filter(q=>q.vivant).length;if(M.t<M.stop&&n<M.max&&(M.nt=(M.nt||0)-1/60)<0){M.nt=.35;const K=['s','o','s','f','o','t','f'],c=K[(M.k=(M.k||0)+1)%7],a=J.camCap+(Math.random()-.5)*2.6,r=5+Math.random()*5,x=Math.max(-15,Math.min(15,h.pos.x+Math.sin(a)*r)),z=Math.max(72,Math.min(105,h.pos.z+Math.cos(a)*r)),q=G.naitre(c,x,z,false);if(q){q.naissance=q.dt0*.35;J.monde.pousser(q.pos,.7,true)}}};R.peur=true;R.dense=3;R.lecon=0;J.dif={...R.dif,suite:.5,jetons:5,esquive:.2};R.su={exec:9,special:9,dirige:9,lie:9,charge:9,parade:9,esquive:9};G.m.U.front.value=74;R.fz=140;R.fv=2.2;G.m.U.casse.value=.42;h.pos.set(0,0,76);h.cap=0;J.camCap=0;h.fureur=70;R.dire=0;M.stop=99;M.max=11;
 let i=0;for(const[c,x,z]of[['s',-2.5,83],['s',2.4,82.4],['o',0,81],['f',-6,88],['f',6.4,87],['t',-9,98],['t',9,97],['s',7,92],['o',-6,82],['o',7,80],['s',-8,94]]){const q=G.naitre(c,x,z,false);if(q){q.naissance=q.dt0*.5;q.att=.3+.35*i++}}for(const q of G.EN)if(q.vivant)q.cran=200}'''
# le colosse : parade, montée par le bras, nuque, dos ouvert, exécution
SC2='''()=>{const h=G.heros,R=G.recit,J=G.J;R.aller('parvis',true);R.cine=null;R.E[R.i].maj=()=>{};for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}const q=M.q=G.naitre('s',1,207,true);q.naissance=9;q.cap=Math.PI;q.pv=q.pv0=1500;q.cuirasse=true;q.att=.35;h.raz();h.pos.set(-.3,0,199);h.cap=0;J.camCap=.12;J.pente=.06;h.fureur=100;R.lecon=0;R.dense=0;M.t2=M.t;M.but=q;M.fil=[];M.cl=.2;M.nn=0;M.phase=0;h.choixG=0;
 for(const[x,z]of[[-9,212],[8,216]]){const o=G.naitre('o',x,z,false);if(o)o.t1=3}
 M.geant=()=>{const u=h.juche;if(u.t<u.T)return;if(M.cl>0)return;if(M.nn<5){M.nn++;M.fait('coup',{},M.S(0,1),'La nuque');M.cl=.40}else if(!M.phase){M.phase=1;M.fait('special',{},M.S(1,1),'Attaque spéciale');M.cl=.6;M.ph=0;M.apres(1.55,()=>{q.lache();q.scene=null;q.etat='faible';q.faible=20;q.pv=q.pv0*.1;});M.apres(2.0,()=>{M.fait('special',{},M.S(1,1),'Exécution');M.fini=1})}};}'''
GRAINE='s=>{let a=s*9301+49297;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}'
NET='''()=>{for(const n in G.heros.tirage){G.heros.tirage[n].s=[];G.heros.tirage[n].der=null}M.tou=0;M.log2=[]}'''
P1="M.apres(5.2,()=>M.fait('saut',{},M.L('Espace'),'Saut'));M.apres(5.45,()=>M.fait('saut',{},M.L('Espace'),'Double saut'));M.apres(5.95,()=>M.fait('coup',{},M.S(0,1),'Plongeon'));M.apres(6.5,()=>{});M.apres(11,()=>{M.tirer=.7})"
if __name__=='__main__':
    if sys.argv[1]=='choix':
        # cherche une prise sans un seul coup reçu ; la rejoue pour vérifier qu'elle est identique
        with sync_playwright() as p:
            for gr in list(map(int,sys.argv[2:])):
                L=[]
                for k in range(2 if len(sys.argv)==3 else 1):
                    g=recit(p,320,180);E=g.evaluate;E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E('av(.5)');E(GRAINE,gr);E(MAITRE);E(NET);E(SC1);E(P1);L.append(E('()=>{for(let i=0;i<1000;i++){M.pas();G.pas(1/60)}return[M.tou,G.bilan(),G.heros.pos.toArray().map(x=>+x.toFixed(4)).join(),M.log2.join(" ")]}'));g.close()
                print(gr,*L,flush=True)
        sys.exit()
    dur=float(sys.argv[1]);pas=int(sys.argv[2]);graine=int(sys.argv[3]);partie=sys.argv[4];film=len(sys.argv)>5
    with sync_playwright() as p:
        g=recit(p,*((1280,720) if film else (640,360)));E=g.evaluate;E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E('av(.5)');E(GRAINE,graine);g.add_style_tag(content=STYLE);E(MAITRE);E(NET);E(SC1)
        if partie=='2':E(SC2)
        else:E(P1)
        E("async()=>{const m=await import('/jeu/src/sons.js');window.JS=[];m.temoin.f=(...a)=>JS.push([+M.t.toFixed(3),...a])}")
        A,Z_=(int(sys.argv[6]),int(sys.argv[7])) if len(sys.argv)>7 else (0,99999)
        R=[];n=int(dur*60);t0=time.time();d=f'/tmp/film/{partie}'
        if film:os.makedirs(d,exist_ok=True)
        for i in range(n):
            if i//2>=Z_:break
            if film:
                # l'image suit la page réelle : le jeu avance de deux pas, une image sur deux est gardée
                E('()=>{M.pas();G.pas(1/60)}')
                (E('G.rendre()'),g.screenshot(path=f'{d}/{i//2:05d}.jpg',type='jpeg',quality=93)) if i%2==0 and i//2>=A and i//2<Z_ else None
                if i%60==0:print(partie,i,round(time.time()-t0),flush=True)
            else:
                E('()=>{M.pas();G.pas(1/60)}')
                if i%pas==0:R.append(vue(g,E('()=>`${M.t.toFixed(1)} ${G.heros.etat} ${M.V().length}`')))
        if film:open(d+'/fini','w').write(str(n))
        if Z_>=n//2:json.dump(E('JS'),open(f'/tmp/film_{partie}.json','w'));print(time.time()-t0,g.err,E('[G.bilan(),G.recit.su]'))
        if R:planche(R,8,f'out/fm{partie}.jpg')
