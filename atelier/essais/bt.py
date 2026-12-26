# un robot joue contre un grand jusqu'au bout : python bt.py code graine reflexe secondes [heros]
from essai import *
c,gr,rf,D_=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);he=sys.argv[5] if len(sys.argv)>5 else 'brother'
with sync_playwright() as p:
    g=ouvrir(p,he,640,360);E=g.evaluate;R=[]
    E("s=>{let a=s*7919+17;Math.random=()=>(a=(a*16807)%2147483647)/2147483647}",gr)
    E("""async([c,he,rf])=>{await G.choisir(he,c);G.difficulte('normale');G.pauser();window.B={t:0,morts:0,par:0,esq:0,ex:0,vus:{},pv:100,lost:0,cd:0,dmg:{}};
     window.jouer=s=>{const n=Math.round(s*60),J=G.J;for(let i=0;i<n;i++){const h=G.heros,k=c!='H'?G.troupe[c]?.[0]:(()=>{let b=null,m=9;for(const q of G.EN){const r=q.menace;if(q.vivant&&r!==null&&r<m){m=r;b=q}}if(b&&m<.6)return b;let d=99;for(const q of G.EN)if(q.vivant&&!q.absente){const l=Math.hypot(q.pos.x-h.pos.x,q.pos.z-h.pos.z)-(q.etat=='faible'?20:0);if(l<d){d=l;b=q}}return b})();if(k?.vivant&&h.vivant&&h.etat!='exec'&&!J.entree){const x=k.tp?.isVector3?k.tp.x-h.pos.x:k.pos.x-h.pos.x,z=k.tp?.isVector3?k.tp.z-h.pos.z:k.pos.z-h.pos.z,a=Math.atan2(x,z);let d=a-J.camCap;d=Math.atan2(Math.sin(d),Math.cos(d));J.camCap+=d*.12;const r=k.menace;B.cd-=1/60;if(k.nomA&&k.etat=='frappe')B.vus[k.nomA]=(B.vus[k.nomA]||0)+1;
        const E_=G.e;if(r!==null&&r<k.fen*.75&&B.cd<0){B.cd=.24;if(Math.random()<rf){if(k.rouge){B.esq++;window.cmd(k.oq?.k===k||k.oq?.L&&!k.oq.z?'saut':'esquive',{dir:Math.random()<.5?[1,0]:[-1,0]})}else{B.par++;window.cmd('coup')}}}
        else if(k.etat=='faible'&&B.cd<0){const D=Math.hypot(k.pos.x-h.pos.x,k.pos.z-h.pos.z)-k.rayon;if(D<4.5){B.cd=.4;window.cmd('special')}else{window.av2=1}}
        else if((r===null||r>.7)&&B.cd<0){B.cd=.30;window.cmd(Math.hypot(k.pos.x-h.pos.x,k.pos.z-h.pos.z)-k.rayon<3.6?'coup':'balle')}
        const D=Math.hypot(k.pos.x-h.pos.x,k.pos.z-h.pos.z)-k.rayon;G.e.direction=()=>D>2.2&&(r===null||r>.5)?[0,1,1]:[0,0,0]}
        if(J.entree)J.entree.fin?.();G.pas(1/60);B.t+=1/60;if(h.pv<B.pv-.5){const q=k?.nomA||k?.etat;B.dmg[q]=Math.round((B.dmg[q]||0)+B.pv-h.pv)}B.pv=h.pv;if(!h.vivant&&!B.m){B.m=1;B.morts++}if(h.vivant)B.m=0;if(h.etat=='exec')B.xt=(B.xt||0)+1/60;else B.xt=0;if(!B.nan&&!(G.cam.position.x<1e9)){B.nan=1;console.error('NAN',B.t,h.etat,h.pos.x,h.pos.y,h.cap,G.J.camCap,G.J.vue,!!G.J.prise,G.J.recul,G.cam.fov,h.ex?.groupe?.titre,G.J.pente,h.vloc,k?.type,k?.pos.x)}if(B.xt>14)return 'EXEC BLOQUEE'}if(c=='H'){const m=G.J.chefMains;return [B.t.toFixed(0),m.on?'on':'mort',m.ph,Math.round(m.a.pv),Math.round(m.b.pv),Math.round(G.heros.pv),B.morts,m.duo?.q].join(' ')}return [B.t.toFixed(0),G.troupe[c]?.[0]?.etat,G.troupe[c]?.[0]?.sceau,Math.round(G.troupe[c]?.[0]?.pv),Math.round(G.troupe[c]?.[0]?.garde),Math.round(G.heros.pv),B.morts].join(' ')}}""",[c,he,rf])
    fin=0
    for i in range(int(D_/2)):
        x=E("s=>jouer(s)",2)
        if i%4==0:print(x,flush=True)
        if len(R)<16 and i%2==0:R.append(vue(g,x))
        if 'BLOQ' in x or g.err:break
        if x.split()[1]=='mort':fin+=1
        if fin>1:break
    print('FIN',x,E("JSON.stringify(B)"),g.err[:3]);planche(R,4,f"out/bt{c}.jpg");g.context.browser.close()
