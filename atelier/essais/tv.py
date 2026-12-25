# bouton « Bande-annonce » du menu : les deux parties s'enchaînent, puis retour au menu ; le film du didacticiel reste le bon
from rq import *
with sync_playwright() as p:
    g=recit(p,800,450);E=g.evaluate
    def mini(i):return lambda r:r.fulfill(body=open(f'/tmp/mini{i}.webm','rb').read(),content_type='video/webm')
    for i in(1,2):g.route(f'**/vitrine-{i}.mp4',mini(i))
    et="()=>[...document.querySelectorAll('#film video')].map(v=>[v.getAttribute('src'),+v.currentTime.toFixed(2),v.paused,v.ended,v.style.opacity,v.error&&v.error.message]).concat([document.getElementById('film').hidden,document.getElementById('accueil').hidden])"
    print(E("document.getElementById('voir').textContent"));E("document.getElementById('voir').click()")
    for k in range(20):g.wait_for_timeout(500);r=E(et);print(r);
    E("document.getElementById('voir').click()");g.wait_for_timeout(900);print(E(et));g.keyboard.press('Enter');g.wait_for_timeout(300);print('passé',E(et),g.err)
