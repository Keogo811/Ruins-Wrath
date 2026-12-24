from essai import *
# bot.py : joueurs simulés, de plus ou moins bons réflexes ; vagues passées et vie perdue
with sync_playwright() as p:
    for n in sys.argv[1:] or ['brother','kitsune']:
        g=ouvrir(p,n,200 if 0 else 330,330);E=g.evaluate
        E('''()=>{window.jouer=(dif,ref,vmax)=>{G.difficulte(dif);for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.proj.vider();const h=G.heros;h.raz();G.vagueA(0);let t=0,clic=0,vu=new Map(),R=[],w=0,pv0=100,pertes=0,pvp=100,coups=0;const J=G.J;let morts=0,tv=0;
          while(t<900){G.pas(1/60);t+=1/60;tv+=1/60;if(h.pv<pvp-.5){pertes+=pvp-h.pv;coups++}pvp=h.pv;const v=G.bilan().vague;if(v!=w){if(w)R.push(w+':'+Math.round(pertes)+'/'+coups+' '+Math.round(tv)+'s');w=v;pertes=0;coups=0;tv=0;if(v>vmax)break}if(!h.vivant){R.push(w+' MORT '+Math.round(pertes)+' '+Math.round(tv)+'s');break}
           let b=null,bd=99;for(const q of G.EN)if(q.vivant&&!q.absente){const d=Math.hypot(q.pos.x-h.pos.x,q.pos.z-h.pos.z)-(q.rayon||0);if(d<bd){bd=d;b=q}const m=q.menace;if(m!==null&&m<q.fen&&!vu.get(q)){vu.set(q,1);if(Math.random()<ref){q.reac=t+.18+Math.random()*.12;clic=Math.max(clic,.42)}}if(m===null)vu.delete(q);if(q.reac&&t>q.reac){q.reac=0;if(q.menace!==null){Math.random()<.5?cmd('coup'):cmd('esquive',{dir:[Math.random()<.5?1:-1,0]});clic=.35}}}
           G.e.bas.clear();if(b){const C=h.pos;G.J.camCap=Math.atan2(b.pos.x-C.x,b.pos.z-C.z);if(bd>2){G.e.bas.add('KeyW');if(bd>5)G.e.bas.add('ShiftLeft')}}clic-=1/60;if(clic<0&&(bd<4||h.contre>0)){cmd(J.faible(h.pos)?'special':'coup');clic=.24}}
          return R.join(' | ')}}''')
        for dif in('facile','normale','brutale'):
            for ref in(0,.4,.8):print(n[:2],dif,ref,E('([d,r])=>jouer(d,r,8)',[dif,ref]),flush=True)
        g.context.browser.close()
