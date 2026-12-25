from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',1100,520);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}')
    E('''async()=>{const Tt=await import('three');G.decor('rempart');for(const q of G.EN){q.vivant=false;q.g.visible=false}G.heros.g.visible=false;G.heros.tr.a.visible=G.heros.tr.b.visible=false;const C=G.J.civils;await C.naitre(12,new Tt.Vector3(0,0,-6));C.liste.forEach((c,i)=>{c.pos.set((i%6-2.5)*.95,0,-6+(i/6|0)*-2);c.cap=[.2,-.5,.6,0,-1.2,2.6][i%6]+(i>5?.4:0);c.etat='peur';c.pose=['crie','recule','tend','terre','guet','f2','m1','f5','crie','tend','recule','guet'][i]});C.liste[8].etat='statue';C.liste[9].etat='gele';C.liste[9].gel=.5;
     window.pose=(x,y,z,a,b,c_,f)=>{const U=G.m.U,c=G.cam;c.fov=f;c.updateProjectionMatrix();c.position.set(x,y,z);c.lookAt(a,b,c_);U.rouge.value=U.vite.value=U.froid.value=0;U.encre.value=0;U.shk.value.set(0,0);G.m.caches.length=0;C.dessiner(0,null);G.m.rendre(new Tt.Vector3(0,0,-6),G.J.fx.groupe)}}''')
    R=[]
    for a in ((0,1.7,-.6,0,.95,-7,46),(1.9,1.5,-3.6,.6,1.1,-6.4,34)):E('a=>pose(...a)',list(a));R.append(vue(g,''))
    planche(R,1,'out/cv2.jpg');print(g.err)
