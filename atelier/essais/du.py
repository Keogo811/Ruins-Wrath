from essai import *
import http.server
with sync_playwright() as p:
    g=recit(p,960,540);E=g.evaluate;R=[]
    g.wait_for_function("!document.getElementById('jouer').disabled",timeout=200000,polling=300)
    E("()=>document.querySelector('#chaps button[data-c=d1c]').click()");g.wait_for_function("window.G?.recit?.libre&&G.recit.actif",timeout=200000,polling=300);g.wait_for_timeout(800);E("()=>{for(let i=0;i<120;i++)G.pas(1/60)}");E("()=>document.getElementById('acc').click()");g.wait_for_timeout(300)
    g.screenshot(path='out/duq.png');print(E("(()=>{const r=document.getElementById('duo').getBoundingClientRect(),q=document.elementFromPoint(r.x+9,r.y+9);return [document.getElementById('accueil').hidden,r.x,r.y,q?.id,q?.tagName].join()})()"))
    E("document.getElementById('duo').click()");g.wait_for_timeout(300);R.append(vue(g,'1'));E("document.querySelector('.p[data-n=brother]').click()");g.wait_for_timeout(300);R.append(vue(g,'2'));E("document.querySelector('.p[data-n=kitsune]').click()")
    g.wait_for_function("!document.getElementById('pause').hidden",timeout=200000,polling=300);R.append(vue(g,'3'));E("document.querySelector('#go').click()");g.wait_for_timeout(500)
    for i in range(3):E("()=>{G.reprendre;for(let i=0;i<120;i++)G.pas(1/60)}");R.append(vue(g,E("[document.getElementById('hud').className,G.EN.filter(q=>q.vivant).map(q=>q.type).join(),G.bilan().vague].join(' ')")))
    print(g.err);planche(R,3,'out/du.jpg');g.context.browser.close()
