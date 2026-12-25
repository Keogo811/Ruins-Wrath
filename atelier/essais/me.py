# me.py perso [liste] : articulation des bras de chaque geste (maximums et instants). Référence : les enchaînements validés.
from essai import *
qui=sys.argv[1]
with sync_playwright() as p:
    g=ouvrir(p,qui,900,600);E=g.evaluate
    r=E('''async qui=>{const C=await import('/jeu/src/corps.js'),P=await import('/jeu/src/poses.js'),A=(await import('/jeu/src/arts.js')).ARTS[qui],K=G.heros,B={};
     A.combo.forEach((c,i)=>B['ref'+i]=c);const S=await import('/jeu/src/partitions.js');for(const k of ['v_dom','v_sub','eB','eAb','eAk','eAc'])B[k]=S.PIECES[qui][k];Object.assign(B,(await import('/jeu/src/defaites.js')).DEFAITES[qui],(await import('/jeu/src/attitudes.js')).ATTITUDES[qui],(await import('/jeu/src/imparables.js')).ROUGES[qui],{assaut:(await import('/jeu/src/assaut.js')).ASSAUT[qui]});if(S.EXTRA)Object.assign(B,S.EXTRA(qui));
     const O={};window.DU={};for(const n in B){const c=B[n],m={};K.pos.set(0,0,0);K.cap=0;K.mode='';K.der=null;K.fk=1;for(const e of 'LR')K.corps.sol[e]={s:0,r:0};K.corps.ar={L:{},R:{}};const s0=P.locale(C.lire(c,0)).p;for(let i=0;i<20;i++)K.afficher(s0,.03);
      for(let t=0;t<c.dur;t+=1/60){K.afficher(P.locale(C.lire(c,t)).p,1/60);for(const e of 'LR'){const q=K.corps.mes[e],w={ta:Math.abs(q.ta),tf:Math.abs(q.tf),tau:Math.abs(q.tau),pli:K.corps.pli[e],dos:-q.az,trav:-q.ax,coude:q.co,s:Math.abs(q.s*57.3)};for(const k in w){const id=k+e;if(!m[id]||w[k]>m[id][0])m[id]=[+w[k].toFixed(k=='dos'||k=='trav'?2:0),+t.toFixed(2)]}const D=DU[n]??={};if(w.ta>105)D['ta'+e]=(D['ta'+e]||0)+1/60;if(w.tau>125)D['tau'+e]=(D['tau'+e]||0)+1/60}}O[n]=m;for(const k in DU[n])DU[n][k]=+DU[n][k].toFixed(2)}return O}''',qui)
    cols=['ta','tf','tau','dos','trav','coude','s'];print('geste'.ljust(12),*[(c+e).rjust(11) for c in cols for e in 'LR'])
    ref={}
    for n,m in r.items():
        if n.startswith('ref'):
            for k,v in m.items():ref[k]=max(ref.get(k,0),v[0])
    print('RÉF max'.ljust(12),*[str(ref[c+e]).rjust(11) for c in cols for e in 'LR'])
    for n,m in r.items():
        if not n.startswith('ref'):print(n.ljust(12),*[(('*' if m[c+e][0]>ref[c+e]*1.05+(.05 if c in('dos','trav') else 4) else '')+f'{m[c+e][0]}@{m[c+e][1]}').rjust(11) for c in cols for e in 'LR'])
    print('durée hors limites :',E('Object.fromEntries(Object.entries(DU).filter(([k,v])=>Object.values(v).some(x=>x>.05)).map(([k,v])=>[k,JSON.stringify(v)]))'))
    print(g.err)
