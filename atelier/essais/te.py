# planche d'une exécution, vue par la caméra du jeu : te.py combattant liste i pas [cas]
from essai import *
n,liste,idx=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')];pas=float(sys.argv[4]) if len(sys.argv)>4 else .13;cas=sys.argv[5] if len(sys.argv)>5 else 's'
with sync_playwright() as p:
    g=ouvrir(p,n,700,450);E=g.evaluate;g.add_style_tag(content='#hud,#pause,#annonce{display:none!important}')
    E("async()=>{window.ART=(await import('/jeu/src/arts.js')).ARTS;if(!G.J.foule&&G.lever)await G.lever()}")
    for i in idx:
        t=E("""([n,l,i,c])=>{G.J.ecole=null;for(const q of G.EN){q.vivant=false;q.g.visible=false;q.scene=null}G.J.mcx.vider();const H=G.heros,J=G.J;H.etat='libre';H.pos.set(0,0,-6);H.cap=0;J.camCap=0;H.pv=100;const T=G.EN.filter(q=>q.type=={s:'statue',o:'ombre',f:'danseuse',t:'soldat'}[c]),q=T[0];q.naitre(0,-4.4,false);q.J=J;q.cap=Math.PI;q.naissance=99;q.dt0=0;q.pv=q.pv0=8;q.etat='faible';q.faible=9;const w=T[1];if(w){w.naitre(1,4,false);w.J=J;w.naissance=99;w.dt0=0;w.pv=60;w.etat='sonne';w.sonne=99}av(.25);q.etat='faible';q.faible=9;const C=ART[n][l][i],T0=H.tirage.exec;H.tirage.exec={suivant:()=>C};H.executer(q,J);H.tirage.exec=T0;return[C.titre,H.ex.fin,H.ex.clip.titre]}""",[n,liste,i,cas]);R=[];k=0
        while k<60 and (E("G.heros.etat")=='exec' or k<int(1/pas)+0):
            E("p=>av(p)",pas);E("G.rendre()");q=vue(g,'%.2f %s'%(k*pas,E("G.heros.etat=='exec'?G.heros.ex.t.toFixed(2):'fin'")));R.append(q);k+=1
        E("av(.4)");E("G.rendre()");R.append(vue(g,'après'));planche(R[:24],6,f'out/ex_{n}_{liste}_{i}.jpg');print(t,k*pas,len(R),g.err)
