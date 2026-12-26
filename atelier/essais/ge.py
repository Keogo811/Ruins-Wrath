# planches des scènes sur les géants : python3 ge.py nom genre n [golem] ; une image tous les pas
from rq import *
def scene(g,nom,genre,n,golem,R,pas=.16,mx=30):
    E=g.evaluate
    r=E('''([genre,n,golem])=>{const h=G.heros;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false;q.scene=null}G.J.proj.vider();h.raz();h.pos.set(0,0,-5);h.cap=0;G.J.camCap=0;G.J.pente=-.05;const q=G.naitre(golem?'g':'s',0,0,!golem);q.naissance=9;q.cap=Math.PI;q.att=99;G.pas(1/60);q.att=99;h.pos.set(0,0,-5-(golem?0:1));if(genre=='exec'||genre=='descente'){q.etat='faible';q.faible=99;q.pv=20;av(.4);if(genre=='descente'){q.etat='sonne';q.pv=600}}else q.pv=600;window.Q=q;window.jg=null;return import('/jeu/src/geants.js').then(m=>{m.jouerGeant(h,q,G.J,genre,n);return h.ex.geant.titre})}''',[genre,n,golem])
    k=0;L=[]
    while k<mx:
        s=E('()=>{const h=G.heros;return[h.etat,h.ex?.i,h.pos.toArray().map(x=>+x.toFixed(1)).join(),Q.vivant,Math.round(Q.pv)]}')
        if s[0]!='exec' and k>1:
            R.append(vue(g,'fin '+str(s)));break
        R.append(vue(g,f'{nom} {r} {k*pas:.2f} {s[1]}'));E('s=>av(s)',pas);k+=1
    return r,k*pas,s
PAS=float(__import__('os').environ.get('PAS','.30'))
if __name__=='__main__':
    with sync_playwright() as p:
        nom=sys.argv[1];g=ouvrir(p,nom,480,320);g.add_style_tag(content='#hud{display:none}');R=[];tot=[]
        for q in sys.argv[2:]:
            a=q.split(':');print(scene(g,nom,a[0],int(a[1]) if len(a)>1 else 0,len(a)>2,R,PAS))
        print(g.err);planche(R,8,f'out/ge_{nom}_{sys.argv[2][0]}.jpg')
