# l'accueil sous plusieurs tailles : python ah.py
from essai import *
with sync_playwright() as p:
    g=recit(p,1280,720);E=g.evaluate;g.wait_for_timeout(900);R=[]
    def v(nom,w=1280,h=720):
        g.set_viewport_size(dict(width=w,height=h));g.wait_for_timeout(700);q=Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90)));q.thumbnail((1280,720));o=Image.new('RGB',(1280,720));o.paste(q,(0,0));R.append(o)
    v('a');
    for i in('traverse','arene','duo'):g.hover('#'+i);v(i)
    g.click('#lng');g.hover('#jouer');v('fr',960,540);v('p',900,1000);g.set_viewport_size(dict(width=1280,height=720))
    g.keyboard.press('ArrowDown');g.keyboard.press('ArrowDown');print(E("document.activeElement.id+' '+[...document.querySelectorAll('#menu .sel')].map(b=>b.id)"))
    print(E("[...document.querySelectorAll('#menu button,#chaps button')].map(b=>{const r=b.getBoundingClientRect();return b.id+' '+(r.right>innerWidth||r.bottom>innerHeight||r.top<0?'HORS':'')}).filter(x=>x.includes('HORS'))"))
    planche(R,2,'out/ah.jpg');print(g.err)
