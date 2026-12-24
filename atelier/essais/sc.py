from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',960,540);E=g.evaluate;R=[]
    E('''()=>{window.net=()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null;q.arr=0}G.J.proj.vider();const h=G.heros;h.raz();h.pos.set(0,0,-10);G.J.camCap=0;h.pv=100}}''')
    def v(l):R.append(vue(g,l).resize((800,450)))
    # vague mêlée
    E('net();G.vagueA(8);av(.1)');E('G.heros.inv=99;av(2.6)');v('vague 9');E('av(1.1)');v('vague 9')
    print('appels',E('[G.m.r.info.render.calls,G.m.r.info.render.triangles]'))
    # ombre au mur
    E('''()=>{net();const q=G.naitre('o',2,-6,false),P=G.J.monde.perchoirs().filter(p=>p.col&&Math.hypot(p.col.x-6,p.col.z+6)<1),p=P.sort((a,b)=>a.p.x-b.p.x)[0];q.absente=false;q.mo='mur';q.mur=p;q.t1=9;q.y=2;q.att=9;G.heros.pos.set(3,0,-9);av(.4)}''');v('mur')
    # ombres qui attaquent
    E('''()=>{net();for(const x of[-2,0,2.5]){const q=G.naitre('o',x,-6,false);q.absente=false;q.mo='rode';q.preparer(G.J,G.heros,'bond')}av(.42)}''');v('ombres');E('av(.16)');v('ombres')
    # bloc fendu
    E('''()=>{net();const q=G.naitre('g',0,0,false);av(1.6);q.att=0;for(let i=0;i<900&&!(q.menace!==null&&q.menace<.34&&q.vol);i++)G.pas(1/60)}''');v('bloc');E('cmd("coup")');E('()=>{const r=G.J.renvoi;let k=0;G.J.renvoi=q=>{k=1;r(q)};for(let i=0;i<60&&!k;i++)G.pas(1/60);G.pas(1/60);G.pas(1/60);G.J.renvoi=r}');v('fendu');E('av(.16)');v('fendu +')
    # balle renvoyée
    E('''()=>{net();const q=G.naitre('t',1,-2,false);av(1);q.att=0;q.ch=9;for(let i=0;i<600&&!(q.menace!==null&&q.menace<.45);i++)G.pas(1/60)}''');v('visée');E('av(.12);cmd("coup")');E('()=>{const r=G.J.renvoi;let k=0;G.J.renvoi=q=>{k=1;r(q)};for(let i=0;i<60&&!k;i++)G.pas(1/60);G.pas(1/60);G.J.renvoi=r}');v('renvoi')
    E('''()=>{net();for(const[c,x,z]of[['f',-1.5,-7],['f',1.5,-6.5],['t',5,2]])G.naitre(c,x,z,false);av(1.2);cmd('coup');av(.3)}''');v('danseuses');E('cmd("coup");av(.28)');v('danseuses')
    print(g.err);planche(R,3,'out/sc.jpg');im=Image.open('out/sc.jpg');im.save('out/sc.jpg',quality=86)
