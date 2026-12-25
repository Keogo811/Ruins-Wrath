from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',960,540);E=g.evaluate;R=[]
    E('''()=>{window.pas=(t,f)=>{for(let i=0;i<t*60;i++){G.heros.pv=100;f?.(i);G.pas(1/60)}};G.vagueA(13);pas(3.2);const q=G.EN.find(q=>q.vivant&&q.colosse);const o=G.EN.find(q=>q.vivant&&q.type=="golem");q.pos.set(0,0,-3);if(o)o.pos.set(5,0,-2);G.heros.pos.set(0,0,-11);G.J.camCap=0;G.J.pente=.05;G.J.effroi=100;G.J.terr=99;G.J.effrayer(24);document.getElementById("annonce").style.display="none"}''')
    for t in (.9,.5,.5,.5,.5,.6):E('t=>pas(t)',t);R.append(vue(g,E("G.EN.filter(q=>q.vivant&&q.geant).map(q=>q.type+' '+q.mode.slice(0,7)+' '+q.pos.distanceTo(G.heros.pos).toFixed(1)).join(', ')")))
    planche(R,2,'out/pa.png');print(g.err)
