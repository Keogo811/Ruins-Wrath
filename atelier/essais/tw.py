# tw.py : la caméra dans les murs, décor par décor ; et changement de combattant après un autre décor
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',860,484);E=g.evaluate;g.add_style_tag(content='#pause,#annonce,#hud{display:none!important}');R=[]
    E("()=>{G.J.film=1;window.place=(x,z,c,p=-.12)=>{const h=G.heros;h.raz();for(const q of G.EN){q.vivant=false;q.g.visible=false}h.pos.set(x,0,z);h.cap=G.J.camCap=c;G.J.pente=p;for(let i=0;i<50;i++){h.pos.x=x;h.pos.z=z;G.J.camCap=c;G.J.pente=p;G.pas(1/60)}}}")
    for d in(sys.argv[1].split(',') if len(sys.argv)>1 else['lycoris','rempart','nef','rivage','ruines']):
        E("d=>{G.decor(d)}",d)
        for a in(.14,):E("a=>place(Math.sin(a)*29.2,Math.cos(a)*29.2,a+Math.PI)",a);E('G.rendre()');R.append(vue(g,d+' %.1f'%a))
        E("()=>{const b=G.lieu.boites.find(b=>!b.mur&&b.h>1.3)||G.lieu.boites[0];place(b.x1+.6,(b.z0+b.z1)/2,Math.PI/2)}");E('G.rendre()');R.append(vue(g,'plateforme'))
        E("()=>{const b=G.lieu.murs[0];const X=b.x1-b.x0<b.z1-b.z0;X?place(b.x1+.6,(b.z0+b.z1)/2,Math.PI/2):place((b.x0+b.x1)/2,b.z1+.6,0)}");E('G.rendre()');R.append(vue(g,'mur'))
        E("()=>{const b=G.lieu.boites.filter(b=>!b.mur&&!b.pv).sort((a,b)=>b.h-a.h)[0];place(b.x1+.6,(b.z0+b.z1)/2,Math.PI/2,-.3)}");E('G.rendre()');R.append(vue(g,'haute'))
        E("()=>{const c=G.lieu.colonnes[0];place(c.x+1.2,c.z,Math.PI/2)}");E('G.rendre()');R.append(vue(g,'colonne'))
        E("a=>place(Math.sin(a)*29.6,Math.cos(a)*29.6,a+2.1,-.3)",.14);E('G.rendre()');R.append(vue(g,'biais'))
    print(g.err);planche(R,6,'out/tw.jpg')
    E("()=>G.decor('vagues')");E("()=>G.vagueA(6)");E("()=>{G.J.film=0;av(.5);G.J.film=1}");a=E("G.lieu.nom")
    E("async()=>{await G.choisir('brother')}");print(a,'->',E("G.lieu.nom"),'visibles',E("()=>G.J.scene.children.filter(o=>o.visible&&o.type=='Group'&&o.children.length>12).length"),E("()=>G.decors.map(n=>[n,G.bati(n).groupe.visible])"))
