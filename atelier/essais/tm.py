# nouveaux ennemis : images de jeu à plusieurs instants
from essai import *
QUI=sys.argv[1:] or ['m','p','r']
with sync_playwright() as p:
    g=ouvrir(p,'brother',960,540);E=g.evaluate;R=[]
    E('''()=>{window.net=()=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.foule.vider();G.J.maree.O=[];G.J.proj.vider();const h=G.heros;h.raz();h.pos.set(0,0,-9);G.J.camCap=0;h.pv=100;window.S=[];const J=G.J;if(!J.s0){J.s0=J.subir;J.subir=(k,o)=>{const r=J.s0(k,o);S.push(k.type+':'+r);return r}}}}''')
    V=dict(m=2,p=4,r=7)
    for q in QUI:
        E('net()');E('v=>{G.vagueA(v)}',V[q]);
        for t in ((1.0,2.2,2.5,2.0,2.0,2.0) if q!='r' else (1.2,2.5,2.0,2.0,2.0,2.0)):
            E('t=>{for(let i=0;i<t*60;i++){G.heros.pv=100;G.pas(1/60)}}',t);R.append(vue(g,q+' '+E("G.EN.filter(q=>q.vivant).length+' '+(G.J.maree.O.length)+' '+S.join(' ')")[-60:]))
        print(q,E("S.join(' ')"),E("G.m.r.info.render.triangles+' '+G.m.r.info.render.calls"),'pas ms',E('()=>{const t=performance.now();for(let i=0;i<120;i++){G.heros.pv=100;G.pas(1/60)}return +((performance.now()-t)/120).toFixed(2)}'),g.err)
    planche(R,3,'out/mobs.jpg')
