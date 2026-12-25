# bx.py combattant dif vague : journal d'un combat du joueur simulé
import sys,re
src=open('be.py').read();A=sys.argv
src=src.replace("while(t<T){G.pas(1/60);","let lg=0,ph='';window.JR=[];const jo=x=>JR.push(t.toFixed(1)+' '+x);if(!J.m0){J.m0=J.mort;J.mort=k=>{JR.push('   mort '+k.type+' '+(k.pv??'').toString().slice(0,5)+' par '+h.etat+' '+(h.act?.mul||'')+' '+(h.act?.trait?'trait':''));J.m0(k)};J.s1=J.subir;J.subir=(k,o)=>{const r=J.s1(k,o);JR.push('   subir '+k.type+' '+r);return r}}while(t<T){G.pas(1/60);if(t-lg>.5){lg=t;const P=J.foule.troupes[0],K=G.troupe.k[0];jo(h.etat+' pv'+Math.round(h.pv)+' fu'+Math.round(h.fureur)+' peur'+Math.round(J.effroi)+' terr'+Math.round(J.terr)+' mait'+J.mait.toFixed(1)+(P?' PH '+P.etat+' '+P.M.length+' v'+P.volee+' p'+P.paree:'')+(J.maree.vivant?' MA '+J.maree.O.length+' m'+J.maree.M_.length+(J.maree.vague?' V':'')+(J.maree.mere?' mere'+Math.round(J.maree.mere.pv)+J.maree.mere.etat:''):'')+(K.vivant?' K '+K.etat+' '+K.nomA+' g'+Math.round(K.garde)+' pv'+Math.round(K.pv)+' s'+K.sceau+' f'+K.file:''))}")
src=src.replace("print(n[:2],dif","print('\\n'.join(E('JR')));print(n[:2],dif")
sys.argv=['be.py',A[1],A[2],'.9',A[3],'1'];exec(src)
