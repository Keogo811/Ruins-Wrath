# images fixes et courts extraits animés de la campagne, pour le README
from essai import *
import os
O='/tmp/doc';os.makedirs(O,exist_ok=True)
FIXES=[('navire',9.5,'navire'),('fete',3.0,'garde'),('fete',12.6,'etals'),('ciel',3.4,'oeil'),('rocher',28.6,'tir')]
ANIM=[('navire',7.6,4.6,'cheveux'),('fete',1.4,3.4,'salut'),('fete',9.4,5.6,'offrandes'),('face',19.6,5.6,'charge')]
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate
    E("()=>document.querySelector('#chaps button[data-c=bete]').click()");g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(500)
    def aller(n,t):
        E("n=>{G.recit.cine=null;G.recit.auto=null;G.recit.apres=[];document.getElementById('sous').className='';document.getElementById('chap').className='';G.recit.aller(n,true)}",n);g.wait_for_timeout(1500)
        while t>0:E("t=>av(t)",min(t,.5));t-=.5;g.wait_for_timeout(20)
    im=lambda q=93:Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=q))).crop((0,84,1280,636))
    if 'fixes' in sys.argv or len(sys.argv)<2:
        for n,t,f in FIXES:aller(n,t);g.wait_for_timeout(1500);E("G.rendre()");im().save(f'{O}/{f}.jpg',quality=88)
    if 'anim' in sys.argv or len(sys.argv)<2:
        for n,t,d,f in ANIM:
            aller(n,t);os.makedirs(f'{O}/{f}',exist_ok=True)
            for i in range(int(d*12)):E("()=>{av(1/24);av(1/24);G.rendre()}");im(90).resize((640,276),Image.LANCZOS).save(f'{O}/{f}/{i:03d}.png')
    print(g.err)
