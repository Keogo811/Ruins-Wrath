# clips et images du README : maîtres, groupe, élites. python cb2.py quoi...
from essai import *
import base64,os,subprocess
def clip(g,nom,n,js='',lar=480):
    d=f'out/cz/{nom}';os.makedirs(d,exist_ok=True)
    for i in range(n):
        s=g.evaluate("([i])=>{for(let k=0;k<4;k++){"+js+";G.pas(1/60)}window.CAM&&CAM(i);G.rendre();return document.querySelector('canvas').toDataURL('image/jpeg',.92)}",[i]);open(f'{d}/{i:03d}.jpg','wb').write(base64.b64decode(s.split(',')[1]))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','15','-i',d+'/%03d.jpg','-frames:v',str(n),'-vf',f'scale={lar}:-2','-c:v','libwebp','-loop','0','-q:v','58','-compression_level','6',f'out/{nom}.webp']);print(nom,os.path.getsize(f'out/{nom}.webp'),flush=True)
PREP="()=>{G.J.ecole=null;G.J.film=true;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');G.vagueA(12)}"
def grand(g,c,atts,n,nom,hero=(0,-7),z=6,js=''):
    g.evaluate("""async([c,h0,z,atts])=>{G.decor('cirque');for(const q of G.EN){q.vivant=false;q.g.visible=false;q.effacer?.()}await G.titans.prendre(c);const h=G.heros;h.pos.set(h0[0],0,h0[1]);h.cap=G.J.camCap=0;const k=window.K_=G.naitre(c,0,z,false);G.m.ambiance(k.amb);k.etat='rode';k.att=99;k.capT=Math.PI;k.gr_=k.g2_=k.g3_=1;window.CAM=null;av(.4);window.AT=atts;window.ia=0;window.TIC=()=>{const h=G.heros;h.pv=100;k.att=99;if(k.etat=='rode'&&ia<AT.length&&(window.gap=(window.gap||0)+1/60)>.15){gap=0;k[AT[ia++]](G.J,k.capH??Math.PI)}const r=k.menace;if(r!==null&&r<k.fen*.6&&!(h.inv>.2)){if(k.rouge)cmd(k.oq?.k===k||k.oq?.L&&!k.oq.z?'saut':'esquive',{dir:[Math.random()<.5?1:-1,0]});else cmd('coup')}if(!k.absente)G.J.camCap+=Math.atan2(Math.sin(Math.atan2(k.tp.x-h.pos.x,k.tp.z-h.pos.z)-G.J.camCap),Math.cos(Math.atan2(k.tp.x-h.pos.x,k.tp.z-h.pos.z)-G.J.camCap))*.06}}""",[c,hero,z,atts]);clip(g,nom,n,'TIC();'+js)
Q=sys.argv[1:]
with sync_playwright() as p:
    g=ouvrir(p,'kitsune' if 'k' in Q else 'brother',960,540);g.evaluate(PREP)
    if 'voilee' in Q:grand(g,'B',['noces','passe'],96,'voilee')
    if 'saturne' in Q:grand(g,'S',['ombres','moulin'],92,'saturne',(0,-7),5)
    if 'temple' in Q:grand(g,'M',['dragon','plonge'],96,'temple',(0,-8),6)
    if 'victoire' in Q:grand(g,'V',['plumes'],60,'victoire',(0,-8),7)
    if 'taureau' in Q:grand(g,'T',['cornes','charge'],64,'taureau',(0,-6),6)
    if 'groupe' in Q:
        g.evaluate("""()=>{G.decor('cirque');for(const q of G.EN){q.vivant=false;q.g.visible=false;q.effacer?.()}const h=G.heros;h.pos.set(0,0,-6);h.cap=G.J.camCap=0;window.CAM=null;const L=['s','f','t'].map((c,i)=>{const k=G.naitre(c,[0,1.6,-1.7][i],-6+[1.8,2.4,2.2][i],false);k.sceau=0;return k});av(.05);for(const k of L){k.naissance=9;k.att=99}av(.4);for(const k of L)k.att=99;L[0].etat='faible';L[0].faible=9;Object.defineProperty(G.J,'temps',{configurable:true,value:1000});window.L_=L;window.nn=0;window.TIC=()=>{for(const k of L_)k.att=99;if(++nn==14)G.heros.executer(L_[0],G.J)}}""");clip(g,'groupe',66,'TIC();')
    if 'escalade' in Q:
        grand(g,'T',['charge','bondit'],1,'x',(0,-6),6);g.evaluate("()=>{const h=G.heros,k=K_;h.raz();h.pos.set(0,0,-3.5);h.cap=G.J.camCap=0;k.tp.set(0,0,4);k.capT=Math.PI;k.etat='rode';k.att=99;G.e.direction=()=>h.juche?[0,0,0]:[0,1,1];window.n_=0;window.TIC=()=>{n_++;h.pv=100;k.tmonte=0;if(!h.juche)G.J.camCap=Math.atan2(k.pos.x-h.pos.x,k.pos.z-h.pos.z);if(!h.juche&&n_%24==4)cmd('saut');if(h.juche&&n_%22==0)cmd('coup');if(n_==70)k.charge(G.J,k.capT);if(n_==330&&h.juche){h.fureur=100;cmd('special')}if(k.etat!='frappe')k.att=99}}");clip(g,'escalade',96,'TIC();')
    print(g.err[:2]);g.context.browser.close()
