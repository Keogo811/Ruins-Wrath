# ml.py : toutes les mêlées, les trois rivaux ; bras hors limites, corps qui s'enfoncent, écarts entre les combattants, erreurs
from essai import *
with sync_playwright() as p:
  for a in sys.argv[1:] or ['brother','kitsune','cuman']:
    g=ouvrir(p,a,480,270) if 0 else ouvrir(p,a,900,600);E=g.evaluate
    for b in ['brother','kitsune','cuman']:
        print(a,b,E('''async([a,b])=>{G.difficulte('normale');await G.choisir(a,b);const R=G.troupe.x[0],h=G.heros;let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();G.J.film=0;const O={ta:0,tau:0,n:0,saut:0,durs:[],mur:0},W={};
         for(let i=0;i<8;i++){for(let j=0;j<20;j++){h.pv=100;h.inv=9;G.pas(1/60)}if(G.J.sc.en)G.J.sc.fin();h.etat='libre';h.act=null;R.etat='marche';R.pv=R.pv0;R.garde=0;const br=i%3==2;if(br){h.pos.set(R.pos.x+1.8,0,R.pos.z)}const ty=(a=='kitsune'||b=='kitsune')&&i%4==1?'eclair':'melee';if(!G.J.sc.lancer(ty,R,{bref:ty=='melee'&&br,bombe:i%4==3})){O.non=(O.non||0)+1;continue}const P=G.J.sc.en.P;O.durs.push(+G.J.sc.en.dur.toFixed(1));let l=[h.pos.clone(),R.pos.clone()],k=0;
          while(G.J.sc.en&&k++<700){G.pas(1/60);const S=G.J.sc.en;if(!S)break;O.n++;[h,R].forEach((q,j)=>{for(const e of'LR'){const m=q.corps.mes[e];if(!m)continue;const s=S.P[Math.max(0,S.i)],nm=q.nom+' '+(s.x==j?'att ':'vic ')+(s.S||['eclair']).join('+');if(Math.abs(m.ta)>105){O.ta++;W[nm+' ta'+e]=(W[nm+' ta'+e]||0)+1}if(Math.abs(m.tau)>130){O.tau++;W[nm+' tau'+e]=(W[nm+' tau'+e]||0)+1}}const d=q.pos.distanceTo(l[j]);if(d>(S.type=='eclair'?1.2:.95))O.saut=Math.max(O.saut,+d.toFixed(2));l[j]=q.pos.clone()});if(S.mur)O.mur=1}}
         O.W=Object.entries(W).sort((a,b)=>b[1]-a[1]).slice(0,5).map(x=>x.join(':'));return JSON.stringify(O)}''',[a,b]),g.err,flush=True)
