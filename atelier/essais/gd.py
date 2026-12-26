# gd.py perso : la phalange des Gardiens et ses civils, à côté des statues → out/gd_<perso>.jpg
from essai import *
a=sys.argv[1]
with sync_playwright() as p:
    g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}');E("async a=>{G.difficulte('normale');await G.choisir(a);G.vagueA(4)}",a);R=[]
    print(E("()=>{let n=0;while(!(G.J.foule.troupes[0]&&G.J.foule.troupes[0].etat!='surgit')&&n++<900){G.heros.pv=100;G.heros.inv=9;G.pas(1/60)}const t=G.J.foule.troupes[0];return[n,t?.abri,t?.allie,t?.etat]}"))
    for i in range(6):
        E('''i=>{for(let k=0;k<25;k++){G.heros.pv=100;G.heros.inv=9;G.pas(1/60)}const t=G.J.foule.troupes[0],c=t?t.c:G.heros.pos,q=G.cam,a=(t?t.cap:0)+[.5,2.6,0,-.7,.2,3][i],d=[5,5,2.6,7,9,4][i];window.C0=c.clone();G.J.prise=()=>{q.position.set(c.x+Math.sin(a)*d,[1.4,1.6,1.5,2.4,3.2,1.5][i],c.z+Math.cos(a)*d);q.lookAt(c.x,1.0,c.z);q.fov=50;q.updateProjectionMatrix()};G.pas(1/60);G.rendre()}''',i);R.append(vue(g,str(i)))
    E('''()=>{G.J.prise=()=>{const q=G.cam;q.position.set(C0.x+3.5,2,C0.z+3.5);q.lookAt(C0.x,.7,C0.z)};const t=G.J.foule.troupes[0];let n=0;for(const p of [...(t?.L||t?.membres||G.J.foule.pantins)].filter(p=>p&&p.vivant&&p.gardien).slice(0,6))p.mourir(G.J,p.avant().multiplyScalar(-6))}''')
    for i in range(3):
        E('n=>{for(let k=0;k<n;k++){G.heros.pv=100;G.heros.inv=9;G.pas(1/60)}G.rendre()}',[8,14,40][i]);R.append(vue(g,'mort'+str(i)))
    planche(R,3,f'out/gd_{a}.jpg');print(g.err)
