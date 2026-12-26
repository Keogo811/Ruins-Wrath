# images des chapitres, en hauteur : python ch.py étape début fin pas [LxH] ; ou : étape =t1,t2 LxH pour garder
from essai import *
import base64
ET,a,b,pas=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]);L,H_=map(int,(sys.argv[5] if len(sys.argv)>5 else '320x500').split('x'))
with sync_playwright() as p:
    g=recit(p,L,H_);E=g.evaluate
    if ET=='chute':E("()=>document.querySelector('#jouer').click()");g.wait_for_function("window.G?.recit?.actif",timeout=200000,polling=300)
    else:
        E("async n=>{[...document.querySelectorAll('#chaps button')][1].dataset.c=n;document.querySelector(`#chaps button[data-c=${n}]`).click()}",ET);g.wait_for_function("window.G?.recit?.libre&&G.recit.actif&&G.recit.etape==\"%s\""%ET,timeout=200000,polling=300)
    g.wait_for_timeout(1000);E("s=>{for(let i=0;i<s*60;i++)G.pas(1/60)}",a);t=a;R=[]
    while t<=b+.001:
        d=E("()=>{G.rendre();return document.querySelector('canvas').toDataURL('image/jpeg',.93)}");q=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])));q.save(f'out/ch_{ET}_{t:.1f}.jpg' if L>400 else 'out/_.jpg',quality=93);dr=ImageDraw.Draw(q);dr.text((4,4),f'{ET} {t:.1f}',fill='yellow');R.append(q);E("s=>{for(let i=0;i<Math.round(s*60);i++)G.pas(1/60)}",pas);t+=pas
    w=Image.new('RGB',(L*len(R),H_))
    for i,q in enumerate(R):w.paste(q,(i*L,0))
    w.save(f'out/chp_{ET}.jpg',quality=85);print(ET,len(R),g.err[:2]);g.context.browser.close()
