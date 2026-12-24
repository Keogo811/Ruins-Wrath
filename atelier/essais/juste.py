from essai import *
import re,json,os
JS=re.search(r"JS='''(.*?)'''",open('ar.py').read(),re.S).group(1)
f='out/juste.json';J=json.load(open(f)) if os.path.exists(f) else {}
quoi=sys.argv[1].split(',') if len(sys.argv)>1 else ['brother','kitsune','cuman'];filtre=sys.argv[2] if len(sys.argv)>2 else None
with sync_playwright() as p:
    for n in quoi:
        g=ouvrir(p,n,330,330);g.evaluate(JS,[n,'combo'])
        g.evaluate('''async()=>{const A=await import('/jeu/src/arts.js'),C=await import('/jeu/src/choregraphe.js');window.A=A;window.resoudre=(n,genre,i)=>{const[titre,S,o]=A.LISTES[n][genre][i],lib=A.TECHNIQUES[n];const ES=['p_recule','p_dessous','p_glisse'];
 const comp=J=>{const c=C.composer(n,lib,S,{genre,titre,...o,j:J});AR[0]=c;window.CL=null;return c};
 const c0=comp(null),N=c0.impacts.length,L=c0.impacts.map(h=>lib[h[1]].l?.055:.02);
 const mesure=J=>{const c=comp(J.map((q,k)=>[q[0],L[k],q[2],q[3]]));return c.impacts.map((h,k)=>{const cle=h[3],w=lib[h[1]].w,par=h[2]=='parade',pa=h[1].startsWith('passe')||h[1]=='projette'||h[1]=='jette';let b=9,Q=[];for(let t=cle-(pa?.078:.016);t<=cle+(par?.004:L[k]-.004);t+=.006){aller(0,Math.max(0,t));let q=contact();q=par?q.bras[w]??9:w=='coude'?q.mainR:q[w];Q.push([t-cle,q]);if(q<b)b=q}
   const pr=Q.find(q=>q[1]<=Math.max(b+.015,-.03)),cible=par?.0:w=='lame'?-.04:w=='tir'?-.05:.0,q=J[k],e=b-cible,skip=ES.includes(h[1]);
   return{b,r:skip||par||w=='tir'?-.004:pr[0],cout:skip?0:(e>0?e:-e*.4)+.10*Math.abs(q[0])+.14*Math.abs(q[2])+.2*Math.abs(q[3])}})};
 let J=Array.from({length:N},()=>[0,0,0,0]),M=mesure(J);
 for(const pas of[.24,.12,.06,.12,.05,.025])for(const ax of[0,2,3])for(const s of[1,-1]){const T=J.map((q,k)=>{const z=[...q];if(M[k].cout>.03)z[ax]=Math.max([-.6,0,-.5,-.25][ax],Math.min([c0.impacts[k][2]=='parade'?.75:.4,0,.35,.25][ax],z[ax]+s*pas));return z}),P=mesure(T);let ch=0;J=J.map((q,k)=>P[k].cout<M[k].cout-.002?(ch=1,T[k]):q);if(ch)M=mesure(J)}
 return{J:J.map((q,k)=>[q[0],M[k].r,q[2],q[3]].map(x=>+x.toFixed(3))),rap:c0.impacts.map((h,k)=>[h[1],+M[k].b.toFixed(2)])}}}''')
        J.setdefault(n,{})
        for genre in('combo','contre','exec'):
            if filtre and genre!=filtre:continue
            J[n][genre]=[]
            for i in range(9):
                q=g.evaluate('([n,G,i])=>resoudre(n,G,i)',[n,genre,i]);J[n][genre].append(q['J'])
                print(n[:2],genre,i+1,' | '.join(f"{a} {b:+.2f}{' <<<' if b>.09 and a not in('p_recule','p_dessous','p_glisse') else ''} z{z[0]:+.2f} y{z[2]:+.2f} x{z[3]:+.2f} r{z[1]:+.3f}" for (a,b),z in zip(q['rap'],q['J'])),flush=True)
        json.dump(J,open(f,'w'));g.context.browser.close() if g.context.browser else 0
open('jeu/src/justesse.js','w').write("// Mesures faites en jeu : pour chaque chorégraphie composée, à chaque impact [distance, retard, hauteur, côté] (atelier : juste.py).\nexport const JUSTE="+json.dumps(J,separators=(',',':'))+";\n")
