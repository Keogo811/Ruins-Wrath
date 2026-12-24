from essai import *
# t4.py : les 90 chorégraphies jouées en vrai jeu ; contacts, durées, états, images à l'impact
JS='''()=>{const V=G.heros.pos.constructor,V3=(x,y,z)=>new V(x,y,z);const seg=(p,a,b)=>{const d=b.clone().sub(a),t=Math.max(0,Math.min(1,p.clone().sub(a).dot(d)/d.lengthSq()));return p.distanceTo(a.clone().addScaledVector(d,t))},ss=(a,b,c,d)=>{let m=9;for(let i=0;i<=10;i++)m=Math.min(m,seg(a.clone().lerp(b,i/10),c,d));return m};
 window.reset=(faible)=>{for(const q of G.EN){q.vivant=false;q.g.visible=false;q.scene=null}const e=G.EN[1],h=G.heros;e.naitre(0,-9.4,false);e.ech=1;e.g.scale.setScalar(1);e.naissance=9;e.pv=e.pv0=9999;e.att=99;if(faible){e.etat='faible';e.faible=9;e.pv=10}h.raz();h.pos.set(0,0,-12);G.J.camCap=0;G.J.pente=-.13;h.suite=null;window.tou=[];for(let i=0;i<20;i++)G.pas(1/60);e.att=99};
 window.mes=()=>{const h=G.heros,e=G.EN[1],o=k=>e.os(k),P=[];P.push(h.lame());for(const k of['foot_L','foot_R','wrist_L','wrist_R','head','lowerleg01_R','upperarm01_L']){const p=h.os(k);P.push([p,p.clone().add(V3(0,.05,0))])}const S=[[o('root'),o('spine01'),.13],[o('neck01'),o('head').add(V3(0,.1,0)),.09]];for(const x of['L','R'])S.push([o('upperleg01_'+x),o('lowerleg01_'+x),.08],[o('lowerleg01_'+x),o('foot_'+x),.06]);let m=9;for(const[a,b]of P)for(const s of S)m=Math.min(m,ss(a,b,s[0],s[1])-s[2]);return +m.toFixed(2)};
 const J=G.J,c0=J.coup,ex=J.evExec;J.coup=(h,ev,a)=>{const n=J.touches=0;const s0=JSON.stringify(ev);tou.push([ev[1][0],mes()]);c0(h,ev,a)};J.evExec=(h,ev,x)=>{if(['coup','gros','tir'].includes(ev[1])||ev[1]=='brise')tou.push([ev[1][0]+(ev[1]=='brise'&&ev[5]?'T':''),ev[1]=='brise'?0:mes()]);ex(h,ev,x)}}'''
quoi=sys.argv[1:] or ['brother','kitsune','cuman']
with sync_playwright() as p:
    for n in quoi:
        g=ouvrir(p,n,400,300);E=g.evaluate;E(JS);R=[]
        for i in range(10):
            E('i=>{reset();const h=G.heros;h.tirage.combo.s=[(i+1)%10,i]}',i);r=E('''(im)=>{const h=G.heros,e=G.EN[1];cmd('coup');let t=0,L=0,nn=0,sm=h.suite;while(t<6){G.pas(1/60);t+=1/60;if(h.etat=='coup'){if(!sm)sm=h.suite;if(h.suite!==sm)break;if(h.tampon<=0&&h.act.i<sm.seg.length-1)cmd('coup')}else if(t>.3&&h.etat=='libre'&&h.combo==sm.seg.length-1)break;if(!isFinite(h.pos.x+e.pos.x))return'NaN'}const d=Math.hypot(h.pos.x-e.pos.x,h.pos.z-e.pos.z);for(let k=0;k<50;k++)G.pas(1/60);return[sm.titre,+t.toFixed(2),JSON.stringify(tou),+(9999-e.pv).toFixed(0),e.etat,h.etat,+d.toFixed(2)]}''');print(n[:2],'combo',i,r)
        for genre in('contre','exec'):
            for i in range(10):
                E('([i,G0])=>{reset(G0=="exec");const h=G.heros;h.tirage[G0].s=[i]}',[i,genre]);r=E('''(k)=>{const h=G.heros,e=G.EN[1];if(k=='exec')cmd('special');else{h.contrer(e,G.J)}let t=0,q;while(t<7){G.pas(1/60);t+=1/60;if(h.ex)q=h.ex.clip.titre;if(!isFinite(h.pos.x+e.pos.x))return'NaN';if(h.etat!='exec'&&t>.1)break}return[q,+t.toFixed(2),JSON.stringify(tou),e.vivant,h.etat]}''',genre);print(n[:2],genre,i,r)
        print(g.err);g.context.browser.close()
