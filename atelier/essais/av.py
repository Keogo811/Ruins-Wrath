# les tableaux animés de l'accueil : une boucle par mode. python av.py tableau [essai]
import re,time
exec(open('ac.py').read().split("def prendre")[0].replace("quoi=sys.argv[1:]","quoi=sys.argv[1:2]"))
import base64
nom=sys.argv[1];ess=len(sys.argv)>2;L,Hh=(960,540) if ess else (1600,900);FPS=24;N=192;X=14
OUT2="""async()=>{window.Q=(await import('./src/attitudes.js'));window.AT=Q.ATTITUDES||Q.default||Q;window.PO=await import('./src/poses.js');window.cl=x=>Math.max(0,Math.min(1,x));window.pas01=(a,b,t)=>{const u=cl((t-a)/(b-a));return u*u*(3-2*u)};window.W=6.28318/8;
 window.souffle_=(p,t,k=1)=>{const a=Math.sin(t*W*2)*k,b=Math.cos(t*W)*k;return{...p,c:[p.c[0],p.c[1]+.010*a,p.c[2]],t:[p.t[0]+1.6*a,p.t[1]+1.2*b,p.t[2]],h:[p.h[0]-1.0*a,p.h[1]+2.2*b,p.h[2]],ml:[p.ml[0],p.ml[1]+.012*a,p.ml[2]],mr:[p.mr[0],p.mr[1]+.012*a,p.mr[2]]}};
 /* L : [[t0, clip, vitesse]…] */window.joue=(L,t)=>{for(const[t0,c,v]of L){const u=(t-t0)*v;if(u>0&&u<c.dur)return C.lire(c,u)}return C.lire(L[0][1],0)};
 window.un=(f,dt)=>{G.pas(dt);vider();for(const q of PERS)q.visible=true;f();G.rendre();return document.querySelector('canvas').toDataURL('image/jpeg',.93)}}"""
SC={
'histoire':"""()=>{const h=G.heros,U=G.m.U;G.recit.cine=null;const S=scene([11.0,.62,-199.0],Math.PI-.02,2.05,50),v=S(1.02,2.75),c0=[...CAD[0]],r0=[...CAD[1]];
  const p0=C.direct({de:'brother',...structuredClone(K.GARDES.brother),c:[0,-.05,0],b:[-2,-14,0],t:[10,-10,0],h:[14,26,0],pl:[.16,0,.14,16,0],pr:[.16,0,-.12,24,0],ml:[.30,-.80,.22],ol:[[.05,-.8,.6],[0,.6,.8]],mr:[.36,-.78,.14],or:[[-.05,-.9,.4],[0,.4,.9]]},'L');window.BR=acteurB;PERS.push(BR.g);
  window.IM=(t,dt)=>un(()=>{h.g.visible=false;const a=pas01(1.2,1.7,t)*(1-pas01(3.4,3.9,t)),b=pas01(2.2,2.45,t)*(1-pas01(3.4,3.9,t));const s=t*W;let p=souffle_(p0,t);/* la nuque craque, puis il fixe l'objectif */p={...p,h:[p.h[0]-6*a,p.h[1]-30*a+44*b,p.h[2]+20*a-36*b],t:[p.t[0],p.t[1]+8*a-12*b,p.t[2]+3*a-5*b]};const k=pas01(4.6,5.0,t)*(1-pas01(6.9,7.5,t));p={...p,h:[p.h[0]+7*k,p.h[1]-16*k,p.h[2]],t:[p.t[0]+5*k,p.t[1]-6*k,p.t[2]],ml:[p.ml[0]+.05*k,p.ml[1]+.16*k,p.ml[2]+.18*k]};
   BR.corps.vent=.9;BR.g.visible=true;BR.pos.set(...v);BR.cap=.12;BR.afficher(p,dt);
   const sac=(a,b)=>pas01(a,a+.10,t)*(1-pas01(b,b+.12,t));let x=.33+.05*sac(1.0,2.2)-.10*sac(2.2,3.9),y=.40+.03*sac(2.2,3.9)-.05*sac(4.8,7.2);U.vu.value=0;U.casse.value=1;U.oR.value=.50;U.od.value.set(x,y,-.93).normalize();U.regard.value.set(0,0);U.pup.value=.10+.035*sac(1.0,3.0)-.045*pas01(4.8,4.95,t)*(1-pas01(7.0,7.5,t));const bl=q=>{const u=Math.abs(t-q)/.16;return u<1?1-u*u:0};U.paup.value=Math.max(bl(.14),bl(3.95)*.9);
   cadre([c0[0]+.20*Math.sin(s),c0[1]+.05*Math.cos(s),c0[2]-.16*Math.sin(s+1)],r0,50)},dt)}""",
'traverse':"""()=>{const S=scene([.35,.75,-3.0],.10,1.62,44),a=S(.95,4.0),b=S(2.45,4.6),c0=[...CAD[0]],r0=[...CAD[1]],o=C.lire(B.offre,1),g=C.direct(K.GARDES.porc);PERS.push(f_.g,q_.g);
  window.IM=(t,dt)=>un(()=>{G.heros.g.visible=false;const s=t*W,A=Math.sin(s*2),D=Math.sin(s*2+1.4);let p=souffle_(o,t,1.6);p={...p,ml:[p.ml[0]+.05*D,p.ml[1]+.13*A,p.ml[2]+.05*D],mr:[p.mr[0]+.05*A,p.mr[1]-.13*A,p.mr[2]-.05*D],t:[p.t[0],p.t[1]+5*Math.sin(s),p.t[2]+4*A],h:[p.h[0]-4*A,p.h[1]+14*Math.sin(s+.6),p.h[2]+8*Math.sin(s)]};f_.corps.vent=.7;f_.pos.set(a[0],.28+.07*Math.sin(s*2+.7),a[2]);f_.cap=Math.PI+.30;f_.afficher(p,dt);
   const k=pas01(2.6,2.75,t)*(1-pas01(3.6,3.9,t)),k2=pas01(5.6,5.68,t)*(1-pas01(6.6,6.7,t));let w=souffle_(g,t,.7);w={...w,h:[w.h[0],w.h[1]-26*k+22*k2,w.h[2]+18*k-10*k2],t:[w.t[0],w.t[1]-6*k+5*k2,w.t[2]]};q_.pos.set(...b);q_.cap=Math.PI+.75;q_.afficher(w,dt);
   cadre([c0[0]+.28*Math.sin(s),c0[1]+.06*Math.cos(s),c0[2]+.18*Math.cos(s)],r0,44)},dt)}""",
'arene':"""()=>{const S=scene([-1.2,.62,-2.9],.62,1.55,44),a=S(.75,3.6),b=S(2.15,4.5),c0=[...CAD[0]],r0=[...CAD[1]],pk=C.direct({de:'kitsune',...structuredClone(K.GARDES.kitsune)}),pc=C.direct({de:'cuman',...structuredClone(K.GARDES.cuman)});PERS.push(k_.g,c_.g);const M=(p,q,u)=>PO.mix(p,q,u),coller=(p,c,t0,v,t)=>{const u=(t-t0)*v;if(u<=0||u>=c.dur)return p;const e=Math.min(pas01(0,.16,u),1-pas01(c.dur-.22,c.dur,u));return M(p,C.lire(c,u),e)};
  window.IM=(t,dt)=>un(()=>{G.heros.g.visible=false;const s=t*W;k_.corps.vent=1.1+.5*Math.sin(s*2);k_.pos.set(...a);k_.cap=Math.PI+.87;k_.afficher(coller(souffle_(pk,t),KA.chiburi,1.4,.75,t),dt);c_.corps.vent=.8;c_.pos.set(...b);c_.cap=Math.PI+1.07;c_.afficher(coller(souffle_(pc,t),CA.moulinet,4.4,.8,t),dt);
   cadre([c0[0]+.26*Math.sin(s),c0[1]+.05*Math.cos(s),c0[2]-.18*Math.sin(s)],r0,44)},dt)}""",
'duel':"""()=>{const z=.20,S=scene([.5,.7,-3.9],z,1.50,44),a=S(2.25,4.3),b=S(.15,4.4),c0=[...CAD[0]],r0=[...CAD[1]],pb=C.lire(A.brother.combo[0],.10),pk=C.direct({de:'kitsune',...structuredClone(K.GARDES.kitsune)});PERS.push(b_.g,k_.g);const M=(p,q,u)=>PO.mix(p,q,u),coller=(p,c,t0,v,t)=>{const u=(t-t0)*v;if(u<=0||u>=c.dur)return p;const e=Math.min(pas01(0,.16,u),1-pas01(c.dur-.22,c.dur,u));return M(p,C.lire(c,u),e)};
  window.IM=(t,dt)=>un(()=>{const U=G.m.U;G.heros.g.visible=false;const s=t*W;b_.corps.vent=1.0;b_.pos.set(...a);b_.cap=Math.PI/2+z;b_.cap=Math.PI/2+z;b_.afficher(coller(souffle_(pb,t),BA.viens,4.6,.85,t),dt);k_.corps.vent=1.3;k_.pos.set(...b);k_.cap=-Math.PI/2+z;k_.afficher(coller(souffle_(pk,t),KA.penche,1.4,.7,t),dt);
   const bl=q=>{const u=Math.abs(t-q)/.16;return u<1?1-u*u:0};U.paup.value=bl(4.2);
   cadre([c0[0]+.30*Math.sin(s),c0[1]+.05*Math.cos(s),c0[2]+.2*Math.cos(s)],r0,44)},dt)}"""}
PRE={'histoire':"async()=>{vider();window.acteurB=await acteur('brother','brother')}",'traverse':"async()=>{G.decor('nef');vider();window.f_=await acteur('fileuse','statue');window.q_=await acteur('porcelaine','statue')}",'arene':"async()=>{vider();window.k_=await acteur('kitsune','kitsune');window.c_=await acteur('cuman','cuman')}",'duel':"async()=>{G.decor('rivage');vider();window.b_=await acteur('brother','brother');window.k_=await acteur('kitsune','kitsune')}"}
with sync_playwright() as p:
    if nom=='histoire':
        g=recit(p,L,Hh);E=g.evaluate
        E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",'m6c')
        g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape=='m6c'",timeout=200000,polling=300);g.wait_for_timeout(1000);E("()=>{for(let i=0;i<20;i++)G.pas(1/60)}")
    else:g=ouvrir(p,'kitsune' if nom=='arene' else 'brother',L,Hh);E=g.evaluate
    E(CACHE);E(OUT);E(OUT2);print(E("()=>Object.keys(Q)"));E("()=>{const X=AT.ATTITUDES||AT;window.BA=X.brother;window.KA=X.kitsune;window.CA=X.cuman}");E(PRE[nom]);E(SC[nom]);print(g.err)
    T=N/FPS
    for i in range(36):E("t=>IM.length&&void IM(t,1/24)",(T-1.5+i/FPS)%T) if i%1==0 and not ess or i>24 else None
    os.makedirs(f'out/av/{nom}',exist_ok=True);t0=time.time();R=[]
    for i in (range(0,N,16) if ess else range(N+X)):
        d=E("([t,dt])=>IM(t,dt)",[(i/FPS)%T,(16 if ess else 1)/FPS if not ess else 1/24]);open(f'out/av/{nom}/{i:03d}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
        if ess:R.append(Image.open(f'out/av/{nom}/{i:03d}.jpg'))
    print(nom,round(time.time()-t0),'s',g.err[:3])
    if ess:planche(R,4,f'out/av_{nom}.jpg')
    g.context.browser.close()
