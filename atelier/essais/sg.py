# sg.py : signatures et cratères en plein combat, vus par la caméra du jeu
from essai import *
CAS=[('brother','kitsune','rempart',['R.etat=="glisse"&&R.t2>.12','R.etat=="saute"&&R.t2>.3','R.etat=="mural"&&R.mu.ph=="court"&&R.mu.t>.25']),('kitsune','brother','lycoris',['R.etat=="frappe"&&R.run?.i>0&&R.run.L[R.run.i-1].gros','R.etat=="frappe"&&R.run?.i>1','R.etat=="sol"']),('brother','cuman','nef',['R.etat=="frappe"&&R.run?.i>1','R.etat=="sol"&&R.t2>.1','R.etat=="mural"&&R.mu.ph=="court"&&R.mu.t>.4','R.etat=="marche"&&R.v>3']),('kitsune','','ruines',['K.touche&&K.etat=="frappe"&&["fendoir","couperet","bond"].includes(K.nomA)&&K.t>K.clip.touche+.08','K.touche&&K.etat=="frappe"&&["taille","tour","revers","faux"].includes(K.nomA)&&K.t>K.clip.touche+.08','K.etat=="eveil"&&K.t>1.05'])]
with sync_playwright() as p:
    A=[]
    for a,b,d,Q in CAS:
        g=ouvrir(p,a,960,540);E=g.evaluate;g.add_style_tag(content='#pause,#annonce{display:none!important}')
        if b:E("async([a,b,d])=>{G.decor(d);await G.choisir(a,b);window.R=G.troupe.x[0];let n=0;while(!G.J.entree&&n++<400)G.pas(1/60);G.J.entree?.fin()}",[a,b,d])
        else:E("async([a,d])=>{G.decor(d);await G.choisir(a);G.vagueA(9);for(let i=0;i<30;i++)G.pas(1/60);window.K=G.troupe.k[0]}",[a,d])
        for q in Q:
            if 'eveil' in q:E('()=>{K.sceau=2;K.etat="faible";K.mourir(G.J,new G.heros.pos.constructor(0,0,1))}')
            ok=0
            for k in range(30):
                if E('''(()=>{for(let i=0;i<120;i++){const H=G.heros,X=window.R||K;H.pv=100;H.inv=Math.max(H.inv,.2);H.glis=0;const x=X.pos.x-H.pos.x,z=X.pos.z-H.pos.z;G.J.camCap=Math.atan2(x,z);G.J.pente=-.16;G.pas(1/60);if(%s)return true}return false})()'''%q):ok=1;break
            E('G.rendre()');A.append(vue(g,q[:60] if ok else 'RIEN '+q[:50]))
        print(a,b,g.err);g.close()
    planche(A,4,'out/sg.jpg')
