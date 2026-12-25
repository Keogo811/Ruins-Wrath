# joue l'ouverture de bout en bout : reflexe r (0 à 1), images aux moments clés
from essai import *
BOT='''()=>{const V=G.heros.pos.clone();window.bot={r:.8,clic:0,t:0,vu:new Map(),lg:[],morts:0,geste:{},chutes:0};
 window.jouer=(s)=>{const n=Math.round(s*60),h=G.heros,R=G.recit,b=bot,B=G.e.bas;for(let i=0;i<n;i++){b.t+=1/60;b.clic-=1/60;if(R.g)b.geste[R.g[0]]=(b.geste[R.g[0]]||0)+1;B.clear();G.e.tir=false;
  b.obei=(b.obei||0)-1/60;const id=R.c?.id,la=b.r<.1?.45:.2;if(id!==b.id){b.id=id;b.lu=b.t;b.vuC=b.vuC||{};if(id)b.vuC[id]=(b.vuC[id]||0)+1}
  if(R.att||id&&['fonce','acheve','special','secoue'].includes(id)){b.att=(b.att||0)+1/60;if(b.att>la&&b.obei<0){b.obei=.35;b.att=0;const q=R.att||id;if(q=='esquive')cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});else if(q=='fonce')cmd('esquive',{dir:[0,1]});else if(q=='secoue')cmd('saut');else if(q=='acheve'){if(G.J.faible(h.pos))cmd('special')}else if(q=='special')cmd('special');else cmd('coup');b.clic=.4}}else b.att=0;
  if(!R.cine&&(id=='enchaine'||id=='dirige')&&b.obei<0&&h.vivant){b.obei=.55;b.alt=!b.alt;if(id=='enchaine'&&b.alt)cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});else{const L=G.EN.filter(q=>q.vivant&&!q.absente&&q!==h.derC&&q.pos.distanceTo(h.pos)<7);if(L.length&&id=='dirige')G.J.camCap=Math.atan2(L[0].pos.x-h.pos.x,L[0].pos.z-h.pos.z);B.add('KeyW');cmd('coup')}}
  if(R.cine){if(R.etape=='reveil'&&R.cine.i==2&&R.cine.t>1.2)cmd('coup')}
  else if(h.vivant&&!(R.tombe>0)){let k=null,bd=99,m=null;for(const q of G.EN){if(!q.vivant||q.absente||q.naissance<q.dt0*.8)continue;const d=q.pos.distanceTo(h.pos)-q.rayon;if(q.mo=='mur'&&q.t1>99&&d<24){m=q}else if(d<bd){bd=d;k=q}const r=q.menace;if(r!==null&&r<q.fen&&!b.vu.get(q)){b.vu.set(q,1);if(Math.random()<b.r||R.c?.id=='reflexe')q.reac=b.t+.12+Math.random()*.14}else if(r===null)b.vu.set(q,0);if(R.att)q.reac=0;if(q.reac&&b.t>q.reac&&(q.menace!==null)){q.reac=0;cmd('coup');b.clic=.4}}
   const vis=(q)=>{const p=q.pts?q.pts[2]:q.os('spine01'),c=G.cam.position,x=p.x-c.x,z=p.z-c.z;let d=(Math.atan2(x,z)-G.J.camCap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;G.J.camCap+=d*.25;G.J.pente+=(Math.atan2(p.y-c.y,Math.hypot(x,z))-G.J.pente)*.25;return Math.abs(d)<.05};
   if(m&&h.pos.z>27){if(vis(m))G.e.tir=true;if(!k&&h.pos.z<33){}}
   else if(k&&bd<22&&R.etape!='pont'){const c=G.J.monde.chemin(h.pos,k.pos),a=c?c.cap:Math.atan2(k.pos.x-h.pos.x,k.pos.z-h.pos.z);G.J.camCap=a;if(h.juche)k.att=k.att;if(bd>1.6){B.add('KeyW');if(bd>5)B.add('ShiftLeft')}if(k.geant&&!h.juche&&!h.air&&bd<4&&k.etat!='faible'&&Math.random()<.03)cmd('saut');if(k.geant&&h.air&&!h.juche)B.add('KeyW');if(h.juche&&h.juche.t>h.juche.T&&k.menace!==null&&k.menace<.3&&b.r>.7)cmd('saut');if(b.clic<0&&!(k.geant&&h.air&&!h.juche)&&(bd<3.6||h.juche||h.contre>0)){cmd(G.J.faible(h.pos)||h.fureur>66?'special':'coup');b.clic=.26}}
   else{let tx=0,tz=999;const z=h.pos.z,e=R.etape;let s=true;if(e=='place'&&!k){tx=z>82&&z<94?5:0;tz=R.E[R.i].a>6?999:77}if(e=='passage')tx=0;if(e=='parvis')tz=205;
     if(e=='pont'){tx=z<122?0:z<143?2.0:z<150?2.2:z<163?-2.6:0;if(h.mur&&id=='rebond'&&b.obei<0&&b.t-b.lu>la){b.obei=.4;cmd('saut')}const O=[116,127,146.5];for(const o of O)if(z>o-.8&&z<o+.1&&!h.air)cmd('saut');if(h.air&&!h.mur&&h.vy<-2&&h.sauts<2)cmd('saut')}
     let dz=tz-z;if(e!='pont'&&Math.abs(dz)<1&&tz<900)s=false;if(s){const la=Math.max(3,Math.min(6,Math.abs(dz)));const a=Math.atan2(tx-h.pos.x,dz>0?la:-la);let d=(a-G.J.camCap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;G.J.camCap+=d*.2;B.add('KeyW');B.add('ShiftLeft')}}}
  const pv=h.vivant,ch=R.chutes,et=R.etape;G.pas(1/60);if(pv&&!h.vivant)b.morts++;if(R.chutes>ch)b.chutes++;if(R.etape!=et)b.lg.push([R.etape,+b.t.toFixed(1),Math.round(h.pv),b.morts,b.chutes])}return [R.etape,+b.t.toFixed(1),h.pos.toArray().map(x=>+x.toFixed(1)).join(),h.etat,Math.round(h.pv),G.EN.filter(q=>q.vivant).map(q=>q.type[0]+(q.absente?'~':'')).join(''),b.morts,b.chutes]}}'''
if __name__=='__main__':
    r=float(sys.argv[1]) if len(sys.argv)>1 else .8;dep=sys.argv[2] if len(sys.argv)>2 else None;pas=float(sys.argv[3]) if len(sys.argv)>3 else 2.;mx=int(sys.argv[4]) if len(sys.argv)>4 else 60
    with sync_playwright() as p:
        g=recit(p,640,360);E=g.evaluate;R=[];E("document.getElementById('jouer').click()");g.wait_for_timeout(200);E(BOT);E('r=>{bot.r=r}',r);E("av(1);G.recit.passer();av(.1)")
        if dep:E("n=>{G.recit.cine=null;G.recit.titre=false;G.recit.ui;document.body.classList.remove('cine');for(const i of['ph','pb'])document.getElementById(i).style.visibility='hidden';document.getElementById('noir').style.opacity=0;G.heros.piv.rotation.set(0,0,0);G.recit.aller(n,true)}",dep)
        fini=None
        for i in range(mx):
            x=E('s=>jouer(s)',pas);g.wait_for_timeout(30)
            if i%1==0 and len(R)<48:R.append(vue(g,' '.join(map(str,x))))
            if x[0]=='fin':fini=x;break
        print(x,E('JSON.stringify([bot.lg,bot.vuC,G.recit.su,G.recit.morts])'),g.err);planche(R,6,'out/rj.jpg');g.context.browser.close()
