# mécaniques nouvelles, image par image : python mn.py morts|lasso|pris|coeur [heros]
from essai import *
Q=sys.argv[1];hn=sys.argv[2] if len(sys.argv)>2 else 'brother'
JS=dict(
morts=("w","()=>{G.J.tombes=[{type:'statue',x:-2.2,z:4.4,t:G.J.temps},{type:'danseuse',x:2.4,z:3.6,t:G.J.temps}];e.J=G.J;e.tl=0;e.att=9}",7,16,.28,[165,7.5,2.0,1.6]),
lasso=("w","()=>{e.J=G.J;e.etat='lace';e.t2=0;e.res_=e.fini_=0;e.parti=false;e.lueur=false;e.loin=26;e.vol=false;e.T0=.7;e.arr=1;e.passer('l',.1);window.P=1}",7,20,.1,[62,7.5,2.2,1.3]),
pris=("w","()=>{e.J=G.J;e.etat='lace';e.t2=0;e.res_=e.fini_=0;e.parti=false;e.lueur=false;e.loin=26;e.vol=false;e.T0=.7;e.arr=1;e.passer('l',.1);window.P=0}",7,20,.12,[62,7.5,2.2,1.3]),
coeur=("e","()=>{e.J=G.J;for(const[x,z]of[[-3,5],[3.4,4]]){const q=G.naitre('s',x,z,false);q.naissance=9;q.att=9}e.usure=true;e.recolle=false;e.eclater(G.J,new (G.heros.pos.constructor)(0,0,1));e.usure=false;window.P=2}",3.2,20,.1,[60,6.2,2.0,1.4]))[Q]
c,js,Z,n,pas,cam=JS
with sync_playwright() as p:
    g=ouvrir(p,hn,560,420);E=g.evaluate;E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
    E('''([c,z])=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.J.foule.vider();const h=G.heros;h.raz();h.pos.set(0,0,0);h.cap=0;G.J.camCap=0;window.e=G.naitre(c,0,z,false);e.naissance=9;e.cap=Math.PI;e.att=9;e.tl=99;av(.3);e.pos.set(0,0,z);window.P=0}''',[c,Z]);E(js)
    R=[]
    for i in range(n):
        s=E('''([a,d,h,y,s])=>{G.heros.pv=100;for(let k=0;k<Math.round(s*60);k++){if(window.P==1&&e.menace!==null&&e.menace<e.fen*.6){cmd('coup');window.P=0}if(window.P==2&&e.etat=='eclats'&&e.t>.9){cmd('coup');window.P=0}G.pas(1/60)}window.JC=G.heros.etat=='exec';const m=e.pos.clone().lerp(G.heros.pos,.5),c=G.cam,k=a*Math.PI/180;m.y=0;if(!window.JC)c.position.set(m.x+Math.sin(k)*d,h,m.z+Math.cos(k)*d);if(!(window.JC)){c.lookAt(m.x,y,m.z);c.fov=50;c.updateProjectionMatrix();c.updateMatrixWorld()}G.rendre();return e.etat+' '+G.heros.etat+' '+(e.liens?.length??'')+' '+Math.round(e.pv)}''',[*cam,pas]);R.append(vue(g,s))
    planche(R,4,f'out/mn_{Q}.jpg');print(g.err)
