# clips du README : la glace (w1c) et la mise à mort d'une main (x2). python cz.py
from essai import *
import base64,os,subprocess
def tourner(g,nom,n,js):
    d=f'out/cz/{nom}';os.makedirs(d,exist_ok=True)
    for i in range(n):
        s=g.evaluate("([i])=>{for(let k=0;k<4;k++){"+js+";G.pas(1/60)}G.rendre();return document.querySelector('canvas').toDataURL('image/jpeg',.92)}",[i]);open(f'{d}/{i:03d}.jpg','wb').write(base64.b64decode(s.split(',')[1]))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','15','-i',d+'/%03d.jpg','-vf','scale=480:-2','-c:v','libwebp','-loop','0','-q:v','62','-compression_level','6',f'out/{nom}.webp']);print(nom,os.path.getsize(f'out/{nom}.webp'))
def aller(g,n):
    g.evaluate("n=>{const b=[...document.querySelectorAll('#chaps button')][1];b.dataset.c=n;b.click()}",n);g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==\"%s\""%n+("&&!G.recit.att&&G.recit.boss" if n=='x2' else ''),timeout=300000,polling=300);g.wait_for_timeout(1500)
with sync_playwright() as p:
    g=recit(p,960,540)
    aller(g,'w1c');g.evaluate("()=>{for(let i=0;i<8.6*60;i++)G.pas(1/60)}");tourner(g,'miroir',72,"")
    aller(g,'x2');g.evaluate("()=>{const J=G.J,h=G.heros,[a,b]=J.mains;for(let i=0;i<40;i++)G.pas(1/60);J.sc.en=null;h.raz();h.pos.set(0,0,-424);h.cap=J.camCap=Math.PI;a.naitre(4,-434);b.naitre(-7,-440);a.naissance=b.naissance=9;a.att=b.att=99;for(let i=0;i<30;i++){a.att=b.att=99;h.pos.set(0,0,-424);G.pas(1/60)}a.pos.set(1.5,0,-428);a.plier(J);h.fureur=100;for(let i=0;i<20;i++){a.att=b.att=99;G.pas(1/60)}cmd('special')}");tourner(g,'mains',56,"const[a,b]=G.J.mains;a.att=b.att=99;G.heros.pv=100")
    print(g.err[:2])
