# bd.py moi contre dif reussite [img] : duel contre un autre combattant, joué par le joueur simulé
from essai import *
a,b,dif,ref=sys.argv[1:5];im=len(sys.argv)>5 and sys.argv[5]!=''
with sync_playwright() as p:
    g=ouvrir(p,a,860,484);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}')
    E("async([a,b,d])=>{G.difficulte(d);await G.choisir(a,b);window.R=G.troupe.x[0]}",[a,b,dif])
    E('''([ref])=>{const h=G.heros,J=G.J;window.JR=[];window.nan=0;const s1=J.subir;J.subir=(k,o)=>{const r=s1(k,o);JR.push(T.toFixed(1)+'   subir '+r+' '+(R.run?.clip.titre||R.etat)+(R.rouge?' ROUGE':''));return r};window.T=0;let cl=0,vu=0,reac=0,et='',pv=100;window.ST={coups:0,perte:0,mort:0};
     window.joue=(s)=>{const F=T+s;while(T<F){G.pas(1/60);T+=1/60;if(!isFinite(h.pos.x+R.pos.x+R.pos.y+G.cam.position.x))nan++;if(h.pv<pv-.5){ST.coups++;ST.perte+=pv-h.pv}if(!h.vivant&&pv>0){ST.mort++}pv=h.pv;
      if(R.pv0&&R.etat+R.sceau!=et){et=R.etat+R.sceau;JR.push(T.toFixed(1)+' '+R.etat+' s'+R.sceau+' pv'+Math.round(R.pv)+' g'+Math.round(R.garde)+' f'+Math.round(R.fur)+' | moi '+h.etat+' '+Math.round(h.pv)+' D'+Math.hypot(h.pos.x-R.pos.x,h.pos.z-R.pos.z).toFixed(1)+' '+(R.run?.clip.titre||'')+(R.run?' x'+R.run.L.length+(R.run.rouge?' ROUGE':''):''))}
      if(!R.vivant||!h.vivant){G.e.bas.clear();continue}const m=R.menace;if(m!==null&&m<R.fen&&!vu){vu=1;if(Math.random()<ref)reac=T+.14+Math.random()*.10}if(m===null||m>R.fen)vu=0;if(reac&&T>reac){reac=0;if(R.menace!==null){if(R.rouge)cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});else{h.tclic=-9;cmd('coup')}cl=.3}}
      const d=Math.hypot(R.pos.x-h.pos.x,R.pos.z-h.pos.z);G.e.bas.clear();J.camCap=Math.atan2(R.pos.x-h.pos.x,R.pos.z-h.pos.z);if(d>2.2){G.e.bas.add('KeyW');if(d>5)G.e.bas.add('ShiftLeft')}cl-=1/60;if(cl<0&&(d<3.6||h.contre>0)&&(m===null||m>.7||h.contre>0)){cmd(J.faible(h.pos)||h.fureur>=99?'special':'coup');cl=.28}}}}''',[float(ref)])
    if im:
        R=[]
        for i in range(40):E('joue(%s)'%(sys.argv[7] if len(sys.argv)>7 else '.45'));E('G.rendre()');R.append(vue(g,E("R.etat+' '+(R.run?.clip.titre||'')")))
        planche([q for q in R[8:]],4,f'out/bd_{a}_{b}.jpg')
    else:E('joue(120)')
    J=E('JR');print('\n'.join(J[:int(sys.argv[6]) if len(sys.argv)>6 else 60]));print('pièges',E('R.pieges?.n'));print(a,'contre',b,dif,E('JSON.stringify(ST)'),'fin',[x for x in J if 'mort' in x][:2],'bilan',E('JSON.stringify(G.bilan())'),'faux',E('nan'),g.err)
