from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',500,300);E=g.evaluate
    print(E('''()=>{for(const q of G.EN){q.lache?.();q.vivant=false;q.g.visible=false}G.J.film=1;G.decor('rempart');const h=G.heros,O=[];
     for(const an of[.1,.2,.3,.5,.8,1.1])for(const saut of[0,1]){h.raz();h.pos.set(-5,0,-8.6);G.J.camCap=Math.PI/2+an;h.cap=G.J.camCap;G.e.bas.clear();G.e.bas.add('KeyW');G.e.bas.add('ShiftLeft');let r='-',t=0,md=9;for(;t<1.6;t+=1/60){if(saut&&h.pos.z<-9.6&&!h.air&&r=='-')cmd('saut');G.pas(1/60);md=Math.min(md,h.pos.z+10.6);if(h.mur&&r=='-'){r=h.mur.q+' '+t.toFixed(2)+' x'+h.pos.x.toFixed(1)}}O.push(an+(saut?' saut':'')+': '+r+' dmin '+md.toFixed(2)+' fin '+h.pos.x.toFixed(1)+','+h.pos.y.toFixed(1))}return O.join('\\n')}'''))
