# parcours : course sur mur, montée, rétablissement, géants
from essai import *
qui=sys.argv[1:] or ['brother']
with sync_playwright() as p:
    for n in qui:
        g=ouvrir(p,n,640,400);E=g.evaluate;s=lambda t:E('t=>av(t)',t);R=[]
        VID='()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}G.J.proj.vider();G.pas(1/60);for(const q of G.EN){q.vivant=false;q.g.visible=false}}'
        E('''()=>{window.poser=(x,y,z,c)=>{const h=G.heros;h.raz();h.pos.set(x,y,z);h.pv=100;G.J.camCap=c;h.cap=c;G.J.pente=-.13;G.e.bas.clear()};window.trace=(s,f)=>{const L=[];const n=Math.round(s*60);for(let i=0;i<n;i++){for(const q of G.EN)if(!q.garder){q.vivant=false;q.g.visible=false}G.vagueA(0);G.pas(1/60);const h=G.heros;L.push([h.mur?h.mur.q:h.juche?'geant':h.air?'air':h.etat,+h.pos.x.toFixed(2),+h.pos.y.toFixed(2),+h.pos.z.toFixed(2)]);if(f&&f(h,L))break}return L}}''')
        res=lambda L:' > '.join(f'{k}({a[1]},{a[2]},{a[3]})x{c}' for k,a,c in grp(L))
        def grp(L):
            o=[]
            for a in L:
                if o and o[-1][0]==a[0]:o[-1][2]+=1;o[-1][1]=a
                else:o.append([a[0],a,1])
            return o
        # 1. course le long du mur, joueur qui saute puis pousse vers le mur
        E('()=>{poser(21.6,0,-6,.25);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(.25)');E('cmd("saut")');L+=E('trace(.45)');R.append(vue(g,n+' mur'));L+=E('trace(.35)');R.append(vue(g,'mur 2'));print(n,'MUR',res(L));E('cmd("saut")');L=E('trace(.18)');R.append(vue(g,'detente'));L+=E('trace(1.2)');print('   détente',res(L))
        # 2. sans sauter, en biais au sprint
        E('()=>{poser(21.0,0,-6,.5);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(1.6)');print('   sprint en biais',res(L))
        # 3. droit dans un mur
        E('()=>{poser(19,0,2,Math.PI/2);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(.75)');R.append(vue(g,'paroi'));L+=E('trace(.45)');R.append(vue(g,'rebord'));L+=E('trace(.15)');R.append(vue(g,'dessus'));L+=E('trace(.3)');print('   paroi',res(L))
        # 4. plateforme basse, colonne
        E('()=>{poser(-6,0,9,-Math.PI/2);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(1.3)');print('   plateforme',res(L))
        E('()=>{poser(-6,0,-9.5,0);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(.9)');R.append(vue(g,'colonne'));L+=E('trace(.9)');print('   colonne',res(L))
        # 5. mur à mur
        E('()=>{poser(24.0,0,-4.6,.75);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');L=E('trace(.1)');E('cmd("saut")');L+=E('trace(.7)');E('()=>{G.J.camCap=-.55;cmd("saut")}');L+=E('trace(.9)');print('   mur à mur',res(L))
        # 6. géants
        for c,ge in (('g',False),('s',True)):
            E('([c,ge])=>{poser(0,0,-8,0);const q=G.naitre(c,0,0,ge);q.garder=1;q.naissance=9;q.cap=Math.PI;window.K=q;q.att=9;G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}',[c,ge]);L=E('trace(.35)');E('cmd("saut")');L+=E('trace(.4)');E('cmd("saut")');L+=E('trace(.35)');R.append(vue(g,'escalade '+c));L+=E('trace(1.0)');R.append(vue(g,'juché '+c));pv=E('K.pv');E('cmd("coup")');L+=E('trace(.14)');R.append(vue(g,'plante'));L+=E('trace(.4)');print('   géant',c,res(L),'dégâts',pv-E('K.pv'))
            E('()=>{G.e.tir=true}');L=E('trace(.5)');R.append(vue(g,'tir juché'));E('()=>{G.e.tir=false}');m=E('''()=>{for(let i=0;i<400;i++){trace(1/60);if(K.menace!==null&&K.clip.touche==1.2&&K.menace<.25)return [i,K.menace]}return null}''');print('   s\'ébroue',m,E('G.heros.pv'));L=E('trace(.6)');print('   éjecté',res(L),'pv',E('G.heros.pv'));E('()=>{K.garder=0;K.vivant=false;K.g.visible=false}')
        # 7. tir en course sur mur
        E('()=>{poser(21.6,0,-6,.25);G.e.bas.add("KeyW");G.e.bas.add("ShiftLeft")}');E('trace(.2)');E('cmd("saut")');E('trace(.3)');E('()=>{G.e.tir=true;G.J.camCap=-.6}');E('trace(.12)');R.append(vue(g,'tir mur'))
        planche(R,4,f'out/pa_{n}.jpg');print(g.err);g.close()
