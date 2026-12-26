# sg.py moi contre [décor] : le sang d'un coup, image par image, de près puis comme en jeu
from essai import *
a,b=sys.argv[1:3];dec=sys.argv[3] if len(sys.argv)>3 else 'lycoris'
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause,#ui,#hud{display:none!important}');E("async([a,b,d])=>{G.difficulte('normale');G.decor(d);await G.choisir(a,b);window.R=G.troupe.x[0]}",[a,b,dec]);R=[]
    E('()=>{let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin();G.J.film=0;for(let i=0;i<70;i++){G.heros.pv=100;G.pas(1/60)};R.maj=()=>{};window.P0=G.J.prise;window.sur=(d,h,c)=>{const q=G.cam;G.J.prise=()=>{const k=R.pos,a=G.heros.cap+c;q.position.set(k.x+Math.sin(a)*d,k.y+h,k.z+Math.cos(a)*d);q.lookAt(k.x,k.y+1.1,k.z);q.fov=42;q.updateProjectionMatrix()}}}')
    E('''()=>{const h=G.heros;h.pos.set(R.pos.x-1.5*Math.sin(R.cap+3.14159),0,R.pos.z-1.5*Math.cos(R.cap+3.14159));h.cap=R.cap+3.14159;sur(2.8,1.6,3.6);G.pas(1/60);G.J.saigner(R.os('spine01'),R.avant().set(Math.cos(h.cap)+.5*Math.sin(h.cap),.3,-Math.sin(h.cap)+.5*Math.cos(h.cap)),.85)}''')
    for i in range(8):
        E('n=>{for(let i=0;i<n;i++)G.pas(1/60);G.rendre()}',[1,3,3,3,4,5,8,20][i]);R.append(vue(g,'coup '+str(i)))
    E('''()=>{sur(4,1.5,1.5);G.J.saigner(R.os('spine01'),R.avant().multiplyScalar(-1).setY(.3),1.3);G.J.sg.jet(()=>R.os('neck01'),.8,()=>R.avant().multiplyScalar(-.6).setY(.8),1.2)}''')
    for i in range(4):
        E('n=>{for(let i=0;i<n;i++)G.pas(1/60);G.rendre()}',[4,6,14,40][i]);R.append(vue(g,'jet '+str(i)))
    planche(R,4,f'out/sg_{a}.jpg');print(g.err)
