# le Champion : attaques, parade, garde brisée, mise à mort. tk.py combattant [decor]
from essai import *
n=sys.argv[1];dec=sys.argv[2] if len(sys.argv)>2 else 'nef'
with sync_playwright() as p:
    g=ouvrir(p,n,700,450);E=g.evaluate;g.add_style_tag(content='#pause,#annonce{display:none!important}');E("async d=>{G.lever&&await G.lever();window.K=G.troupe.k[0];G.decor(d)}",dec)
    E("()=>{window.net=()=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.scene=null}const h=G.heros;h.raz();G.J.mcx.vider();h.pos.set(0,0,-5);h.cap=0;G.J.camCap=0;h.pv=100;K.J=G.J;K.naitre(0,1.5);K.vivant=true}}");R=[]
    E('net()')
    for i in range(6):E('av(.5)');E('G.rendre()');R.append(vue(g,'entrée'))
    for a,d in(('taille',4),('revers',4),('fendoir',4),('estoc',5),('tour',4),('bond',8)):
        T=E("""([a,d])=>{net();K.naissance=99;K.dt0=0;G.heros.inv=99;K.pos.set(0,0,-5+d);K.file=[];av(.3);K.cap=Math.PI;K.pos.set(0,0,-5+d);G.heros.pos.set(0,0,-5);K.file=[];K.lancer_(G.J,a,.1);return K.clip.touche}""",[a,d])
        for k in range(6):E('p=>{G.heros.inv=9;av(p)}',T/4.3);E('G.rendre()');R.append(vue(g,a))
    planche(R,6,f'out/tk_{n}.jpg');print(g.err);R=[]
    E("()=>{net();K.naissance=99;K.dt0=0;K.pos.set(0,0,-3);K.cap=Math.PI;av(.1);K.etat='marche';K.att=9;K.ouvert=0;cmd('coup')}")
    for k in range(6):E('av(.1)');E('G.rendre()');R.append(vue(g,'bloc '+E('K.etat+" "+K.garde.toFixed(0)')))
    E("()=>{K.etat='marche';K.repondre(G.heros,G.J)}")
    for k in range(6):E('av(.15)');E('G.rendre()');R.append(vue(g,'recule '+E('K.etat+" "+K.garde.toFixed(0)')))
    E("()=>{G.heros.act=null;G.heros.etat='libre';K.briser(G.J)}")
    for k in range(3):E('av(.35)');E('G.rendre()');R.append(vue(g,'brisé'))
    E("()=>{const f=G.J.faible(G.heros.pos);G.heros.executer(f||K,G.J)}");k=0
    while k<40 and(k<3 or E('G.heros.etat')=='exec'):E('av(.16)');E('G.rendre()');R.append(vue(g,'%.2f'%(k*.16)));k+=1
    E('av(.4)');E('G.rendre()');R.append(vue(g,'après'));planche(R[:42],6,f'out/tkx_{n}.jpg');print(len(R),E('K.vivant'),g.err)
