# interruptions : parade pendant une roulade ou un saut, mur, mort ; écart entre la touche Z et ce que montre la caméra
from rq import *
with sync_playwright() as p:
    for n in ['brother','kitsune','cuman']:
        g=ouvrir(p,n,420,340);E=g.evaluate
        E('''()=>{window.haut=()=>{const h=G.heros,r=h.corps.os('root').clone().applyMatrix4(h.int.matrixWorld),t=h.corps.os('head').clone().applyMatrix4(h.int.matrixWorld);return[+(r.y-h.pos.y).toFixed(2),+(t.y-r.y).toFixed(2),+h.roule.toFixed(2),+h.piv.position.y.toFixed(2),h.etat]};
         window.prep=(dir,saut)=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.vagueA(0);const h=G.heros;h.raz();const q=G.naitre('s',0,-1.6,false);q.naissance=9;q.att=9;q.attaquer(q.clip=q.clip||null)}}''')
        for d in ('[1,0]','[-1,0]','[0,-1]','[0,1]','saut'):
            print(n,d,E('''async(d)=>{const{ENNEMI}=await import('/jeu/src/mouvements.js');const h=G.heros;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}h.raz();const q=G.naitre('s',0,-2.2,false);q.naissance=9;q.cap=Math.PI;q.attaquer(ENNEMI.frappe);let i=0;while(q.menace>.34&&i++<200)G.pas(1/60);if(d=='saut'){cmd('saut');av(.1);cmd('saut');av(.12)}else cmd('esquive',{dir:JSON.parse(d)});av(.12);h.contre=0;q.vivant&&(h.tclic=-9);cmd('coup');const L=[];for(let k=0;k<5;k++){av(k==4?2:.1);L.push(haut())}return L}''',d))
        print('  vue/Z',E('''()=>{const h=G.heros,L=[];for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}h.raz();const q=G.naitre('s',0,-2.2,false);q.naissance=9;q.att=99;q.pv=q.pv0=9999;const v=h.pos.clone();G.e.bas.clear();for(let i=0;i<4;i++){cmd('coup');av(.3)}q.vivant=false;q.g.visible=false;G.e.bas.add('KeyW');for(let i=0;i<8;i++){const a=h.pos.clone();av(.12);G.cam.getWorldDirection(v);const m=Math.atan2(h.pos.x-a.x,h.pos.z-a.z),c=Math.atan2(v.x,v.z);L.push(+((m-c)*57.3).toFixed(1))}return L}'''))
        g.close()
