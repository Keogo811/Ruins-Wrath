# robot des chapitres IV et V : python cp6.py étape réflexe pas max [camp] [arrêt]
from essai import *
nom=sys.argv[1];r=float(sys.argv[2]);pas=float(sys.argv[3]);mx=int(sys.argv[4]);camp=sys.argv[5] if len(sys.argv)>5 else 'brother';stop=sys.argv[6] if len(sys.argv)>6 else ''
B='''([r,camp])=>{window.bot={r,t:0,clic:0,vu:new Map(),lg:[],morts:0,rel:0,pris:0,chutes:0,tr:9,sauts:0,degats:0};
 window.jouer=s=>{const n=Math.round(s*60),b=bot,B=G.e.bas,V=G.heros.pos.constructor;for(let i=0;i<n;i++){const h=G.heros,R=G.recit,g=R.REG;b.t+=1/60;b.clic-=1/60;b.tr-=1/60;B.clear();G.e.tir=false;const ph0=g.ph;
  const stop=g.on&&(g.ph=='vu'||g.ph=='monte'&&g.n>=3);if(stop&&b.oubli===undefined)b.oubli=Math.random()>b.r;if(!stop)b.oubli=undefined;
  const vise=p=>{const c=G.cam.position,x=p.x-c.x,z=p.z-c.z;let d=(Math.atan2(x,z)-G.J.camCap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;G.J.camCap+=d*.3;G.J.pente+=(Math.atan2(p.y-c.y,Math.hypot(x,z))-G.J.pente)*.3;return Math.abs(d)<.06};
  if(R.cine){if(R.etape=='d1c'&&R.cine.L.length==1&&!R.choix)cmd(camp=='brother'?'coup':'balle')}
  else if(h.vivant&&!(stop&&!b.oubli)){let k=null,bd=99;for(const q of G.EN){if(!q.vivant||q.absente||q.scene||q.naissance<q.dt0*.8||q.hy>1.5)continue;const d=q.pos.distanceTo(h.pos)-q.rayon;if(d<bd){bd=d;k=q}const m=q.menace;if(m!==null&&m<q.fen&&!b.vu.get(q)){b.vu.set(q,1);if(Math.random()<b.r)q.reac=b.t+.10+Math.random()*.12}else if(m===null)b.vu.set(q,0);if(q.reac&&b.t>q.reac&&m!==null){q.reac=0;if(q.rouge)cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});else cmd('coup');b.clic=.4}}
   const w=G.EN.find(q=>q.vivant&&q.etat=='jette');if(w&&w.arr<w.fen*.8&&b.clic<.2&&Math.random()<b.r){cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});b.clic=.5}
   if(R.duo?.on&&b.tr<0&&(h.pv<38||Math.random()<.002)&&R.duo.comp.pv>50&&!(R.duo.comp.ko>0)){const a=h.nom;cmd('relais');b.tr=5;b.rel++}
   if(k&&bd<24){const c=G.J.monde.chemin(h.pos,k.pos);if(k.etat=='eclats'){if(vise(k.os('head')))G.e.tir=true}else{G.J.camCap=c?c.cap:Math.atan2(k.pos.x-h.pos.x,k.pos.z-h.pos.z);G.J.pente=-.06;if(bd>1.6){B.add('KeyW');if(bd>5)B.add('ShiftLeft')}if(b.clic<0&&(bd<3.6||h.contre>0)){cmd(G.J.faible(h.pos)||h.fureur>66?'special':'coup');b.clic=.26}}}
   else if(/^m\\d|boss/.test(R.etape)){const z=h.pos.z;let tx=0;const V1=z<-52&&z>-81,V2=z<-112&&z>-144;if(V1)tx=4.4;if(V2)tx=-4.4;const a=Math.atan2(tx-h.pos.x,-3.5);let d=(a-G.J.camCap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;G.J.camCap+=d*.2;G.J.pente=-.06;B.add('KeyW');B.add('ShiftLeft');for(const t of G.J.monde.trous||[])if(z<t.z1+1.1&&z>t.z1-.2&&!h.air&&!h.mur&&b.clic<0){cmd('saut');b.clic=.3}if(h.air&&!h.mur&&h.vy<-3&&h.sauts<2&&b.clic<0){cmd('saut');b.clic=.3}if(h.mur&&h.mur.t>1.5&&b.clic<0){cmd('saut');b.clic=.3}}}
  const pv=h.pv,vi=h.vivant,et=R.etape,y=h.pos.y;G.pas(1/60);const h2=G.heros;if(vi&&!h2.vivant&&h2===h)b.morts++;if(h2===h&&h2.pv<pv)b.degats+=pv-h2.pv;if(y<-6.8&&h2.pos.y>-1)b.chutes++;if(ph0=='vu'&&g.ph=='ferme'&&g.t==0&&h2.pv<pv)b.pris++;if(R.etape!=et)b.lg.push([R.etape,+b.t.toFixed(1),Math.round(h2.pv)]);if(!isFinite(h2.pos.x+h2.pos.y+G.cam.position.x))return['NaN']}
  const h=G.heros,R=G.recit;return[R.etape,+b0(),h.nom[0],h.pos.toArray().map(x=>+x.toFixed(1)).join(),h.etat,Math.round(h.pv),R.duo?.on?Math.round(R.duo.comp.pv)+'c':'',G.EN.filter(q=>q.vivant).map(q=>q.type[0]+(q.lie?'*':'')).join(''),R.REG.ph[0]+R.REG.n];function b0(){return bot.t.toFixed(1)}}}'''
with sync_playwright() as p:
    g=recit(p,640,360);E=g.evaluate;R=[]
    E("async n=>{[...document.querySelectorAll('#chaps button')].find(b=>b.dataset.c=='bete').dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",nom)
    g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(900);E(B,[r,camp])
    if camp=='kitsune':E("()=>{G.recit.camp='kitsune'}")
    for i in range(mx):
        x=E('s=>jouer(s)',pas);g.wait_for_timeout(120)
        if len(R)<42:R.append(vue(g,' '.join(map(str,x))))
        if x[0] in('finc','NaN',stop) or len(g.err)>2:break
    g.wait_for_timeout(1500);g.screenshot(path='out/fin.png');print(x,E("JSON.stringify([bot.lg,{morts:G.recit.morts,m:bot.morts,rel:bot.rel,pris:bot.pris,chutes:bot.chutes,deg:Math.round(bot.degats)},G.recit.duo.score])"),g.err[:4]);planche(R,7,'out/cp6.jpg');g.context.browser.close()
