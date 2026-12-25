# scènes précises sur les nouveaux ennemis
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',960,540);E=g.evaluate;R=[]
    E('''()=>{window.net=()=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.foule.vider();G.J.maree.O=[];G.J.proj.vider();const h=G.heros;h.raz();h.pos.set(0,0,-9);G.J.camCap=0;G.J.effroi=0;h.pv=100;window.S=[];const J=G.J;if(!J.s0){J.s0=J.subir;J.subir=(k,o)=>{const r=J.s0(k,o);S.push(k.type+':'+r);return r}}};
     window.va=(v)=>{net();G.vagueA(v);G.pas(1/60)};window.pas=(t,f)=>{for(let i=0;i<t*60;i++){G.heros.pv=100;f?.(i);G.pas(1/60)}};
     window.vise=(q,d=2.2)=>{const h=G.heros;G.J.camCap=Math.atan2(q.x-h.pos.x,q.z-h.pos.z);G.J.pente=-.08};window.F=()=>G.J.foule.pantins.filter(p=>p.vivant)}''')
    ph="G.J.foule.troupes[0]"
    # 1. de face : bloqué
    E('va(4)');E('pas(1.8)');E(f'()=>{{const P={ph};P.c.set(0,0,-5);P.cap=Math.PI;P.att=99;for(const m of P.M)P.place(m,m.pos)}}');a=E('F().length');E('()=>{pas(1.2,i=>{if(i%18==0)cmd("coup")})}');R.append(vue(g,'face'));print('de face : avant',a,'après',E('F().length'),'boucliers perdus',E('F().filter(p=>!p.arme).length'))
    # 2. parade de la volée
    E(f'()=>{{const P={ph};if(P)P.att=0}}');r=E('''()=>{for(let i=0;i<900;i++){G.heros.pv=100;G.pas(1/60);const q=G.EN.find(q=>q.menace!==null&&q.menace<=.24&&q.type=="pantin");if(q){cmd("coup");return i}}return -1}''');E('pas(.10)');R.append(vue(g,'parade'));E('pas(.5)');R.append(vue(g,'ouverte'));E('pas(.6)');print('volée parée',r,'restent',E('F().length'),'état',E(f'{ph}?.etat'),E('S.slice(-3).join()'))
    # 3. plongeon au milieu
    E('va(4)');E('pas(1.8)');E(f'()=>{{const P={ph};P.c.set(0,0,-6);P.cap=Math.PI;P.att=99;for(const m of P.M)P.place(m,m.pos);G.heros.pos.set(0,3.2,-5.2);G.heros.air=true;G.heros.sauts=1;cmd("coup")}}');a=E('F().length');E('pas(.55)');R.append(vue(g,'plongeon'));print('plongeon : ',a,'->',E('F().length'),E('G.heros.etat'))
    E('()=>{pas(6,i=>{const q=F().find(p=>1);if(q)vise(q.pos);if(i%14==0)cmd("coup");if(i%120==60)cmd("special")})}');R.append(vue(g,'débandade'));print('après 6 s : ',E('F().length'),E('F().map(p=>p.etat).join()'),'effroi',E('Math.round(G.J.effroi)'))
    # 4. marée
    E('va(2)');E('pas(2.2)');a=E('G.J.maree.O.length');E('()=>{pas(3,i=>{const q=G.J.maree.cible(G.heros.pos,G.J.camCap,9,3);if(q)vise(q.pos);if(i%14==0)cmd("coup")})}');R.append(vue(g,'marée frappée'));print('marée',a,'->',E('G.J.maree.O.length'),'cercle',E('+G.J.maree.cercle.toFixed(2)'),E('S.join()'))
    E('()=>{G.J.maree.tv=0;G.J.maree.meute=null;pas(1.35)}');R.append(vue(g,'vague dressée'));r=E('''()=>{for(let i=0;i<300;i++){G.heros.pv=100;G.pas(1/60);const q=G.J.maree;if(q.vague&&q.menace!==null&&q.menace<.22){cmd("coup");return i}}return -1}''');a=E('G.J.maree.O.length');E('pas(.35)');R.append(vue(g,'vague parée'));print('vague parée',r,a,'->',E('G.J.maree.O.length'),E('S.slice(-3).join()'))
    r=E('()=>{for(let i=0;i<60*70;i++){G.heros.pv=100;const q=G.J.maree.cible(G.heros.pos,G.J.camCap,12,3.2);if(q)vise(q.pos);if(i%12==0)cmd("coup");G.e.bas.clear();if(q&&q.pos.distanceTo(G.heros.pos)>2)G.e.bas.add("KeyW").add("ShiftLeft");G.pas(1/60);if(!G.J.maree.vivant)return +(i/60).toFixed(1)}return "reste "+G.J.maree.O.length}');E('G.e.bas.clear()');print('marée vidée en',r)
    # 5. grappe
    E('va(7)');E('pas(3)');q='G.troupe.r[0]';E(f'()=>{{const q={q};q.pos.set(0,0,-1);q.cap=Math.PI;G.heros.pos.set(0,0,-8);G.J.camCap=0;pas(.3)}}');R.append(vue(g,'grappe'))
    E(f'()=>{{const q={q};for(let i=0;i<9;i++){{q.blesser(95,"torse",[1,0,0],1,q.avant().multiplyScalar(4),G.J);pas(.12)}}}}');R.append(vue(g,'grappe effeuillée'));print('grappe',E(f'[{q}.C.length,{q}.n0,Math.round({q}.pv),F().length,F().map(p=>p.etat).join()].join(" | ")'));E('pas(1.2)');R.append(vue(g,'fuyards'))
    E(f'()=>{{const q={q};q.blesser(q.pv-q.pv0*.2,"torse",[1,0,0],1,q.avant(),G.J);pas(.6);G.heros.pos.copy(q.pos).addScaledVector(q.avant(),4);cmd("special")}}');E('pas(.9)');R.append(vue(g,'exécution '+E(f'{q}.etat')));E('pas(1.2)');R.append(vue(g,'exécution 2'));E('pas(2.2)');R.append(vue(g,'mort'));print('exécutée',E(f'{q}.vivant'),E('G.heros.etat'),E('F().length'))
    # 6. terreur
    E('va(13)');E('pas(3)');E('()=>{G.J.effroi=100;G.J.terr=99;G.J.effrayer(24)}');E('pas(.12)');R.append(vue(g,'terreur'));E('pas(1.7)');E('()=>{const q=G.EN.find(q=>q.vivant&&q.geant);vise(q.pos)}');E('pas(.3)');R.append(vue(g,'terreur 2 '+E("G.EN.filter(q=>q.vivant).map(q=>q.type+':'+q.mode.slice(0,6)).join(' ')")));E('pas(1.2)');E('()=>{const q=G.EN.find(q=>q.vivant&&q.colosse);if(q)vise(q.pos)}');E('pas(.2)');R.append(vue(g,'terreur 3'));E('pas(6)');print('terreur finie',E('G.J.tterr'),E('G.J.nterr'),E('Math.round(G.J.effroi)'))
    planche(R,3,'out/scenes.jpg');[q.save(f'out/sc_{i}.jpg') for i,q in enumerate(R)];print(g.err)
