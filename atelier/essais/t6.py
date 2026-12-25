from essai import *
import random
quoi=[a for a in sys.argv[1:] if len(a)>1] or ['brother','kitsune','cuman']
with sync_playwright() as p:
    for n in quoi:
        g=ouvrir(p,n,700,450);E=g.evaluate;g.on('requestfailed',lambda r:print('ECHEC',r.url) if '127.0.0.1' in r.url else 0)
        E('''()=>{window.net=(ec)=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.proj.vider();G.J.foule.vider();G.J.maree.O=[];const h=G.heros;h.raz();h.pos.set(0,0,-10);G.J.camCap=0;h.pv=100;window.S=[];const J=G.J;if(!J.s0){J.s0=J.subir;J.subir=(k,o)=>{const r=J.s0(k,o);S.push(r);return r}}}}''')
        # chaque ennemi : parade au bouton, esquive puis contre, coup reçu, mise à mort à l'arme blanche et au pistolet
        for c,z in (() if 'v' in sys.argv else (('s',-7),('f',-7),('t',-1),('o',-6),('g',-1))):
            o=[]
            for quoi_ in ('pare','esquive','rien','tuer','balle'):
                r=E('''([c,z,q])=>{net();const e=G.naitre(c,0,z,false),h=G.heros;let t=0,fait=0,fin=0,pv=e.pv,min=9;for(;t<14;t+=1/60){if(q!='rien'&&q!='tuer')h.pv=100;const m=e.menace;if(m!==null)min=Math.min(min,m);
                  if(q=='pare'&&m!==null&&m<e.fen*.7&&!fait){cmd('coup');fait=t}if(q=='esquive'&&m!==null&&m<e.fen*.7&&!fait){cmd('esquive',{dir:[1,0]});fait=t}if(q=='esquive'&&h.contre>0&&fait&&t>fait+.12&&!fin){cmd('coup');fin=t}
                  if(q=='tuer'){h.pv=100;if(Math.random()<.10)cmd('coup');if(Math.random()<.02)cmd('special')}if(q=='balle'){h.inv=1;const C=G.cam.position,dx=e.pos.x-C.x,dz=e.pos.z-C.z;G.J.camCap=Math.atan2(dx,dz);G.J.pente=Math.atan2(e.pos.y+(e.y||0)+e.haut*.6-C.y,Math.hypot(dx,dz));G.e.tir=true}
                  G.pas(1/60);if(!isFinite(h.pos.x+e.pos.x+G.cam.position.x))return'NaN';if(!e.vivant)break;if((q=='pare')&&fait&&t>fait+1.6)break;if(q=='esquive'&&fin&&t>fin+2)break;if(q=='rien'&&S.includes('touche'))break}G.e.tir=false;return[q,+t.toFixed(1),S.slice(-3).join(','),e.vivant?'pv '+Math.round(e.pv/pv*100)+'%':'mort',h.etat,Math.round(h.pv)]}''',[c,z,quoi_]);o.append(r)
            print(n[:2],c,*o)
        print('  ',g.err)
        # vagues enchaînées au hasard
        random.seed(3);E('()=>{net();G.vagueA(0)}');nan=0;mx=0
        for v in range(20):
            E('v=>{net();G.vagueA(v);av(.1)}',v)
            for i in range(34):
                q=random.choice(['coup','coup','coup','coup','special','esquive','saut','recharge']);E('([q,x,z,c,t])=>{cmd(q,{dir:x||z?[x,x?0:z]:[0,1]});G.e.bas.clear();if(c)G.e.bas.add("KeyW");if(c>1)G.e.bas.add("ShiftLeft");G.e.tir=t;G.heros.pv=Math.max(G.heros.pv,70)}',[q,random.choice([-1,0,0,1]),random.choice([-1,1,1]),random.choice([0,1,2]),random.random()<.2]);E('av(.3)')
                nan+=E('()=>[G.heros.pos,...G.EN.map(q=>q.pos),G.cam.position].some(p=>!isFinite(p.x+p.y+p.z)||Math.abs(p.y)>60)')
            mx=max(mx,E('()=>{const t=performance.now();for(let i=0;i<60;i++)G.pas(1/60);return (performance.now()-t)/60}'));E('G.rendre()');print('    v',v+1,E('G.lieu.nom+" abattus "+G.bilan().total+" foule "+G.J.foule.pantins.filter(p=>p.vivant).length+" ombres "+G.J.maree.O.length+" grappe "+(G.troupe.r[0].vivant?G.troupe.r[0].C.length+"/"+Math.round(G.troupe.r[0].pv):"-")+" peur "+Math.round(G.J.effroi)+" terreur "+Math.round(G.J.terr)+"/"+G.J.nterr'),flush=True)
        print('   vagues',E('JSON.stringify(G.bilan())'),'faux',nan,'err',g.err,'pas max ms',round(mx,2),flush=True);g.context.browser.close()
