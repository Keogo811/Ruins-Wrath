from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'kitsune',1280,720);E=g.evaluate
    E("async()=>{await G.choisir('kitsune','brother');await G.enr.preparer(false);for(let i=0;i<20;i++){G.pas(1/60);G.rendre()}}");E("()=>{document.getElementById('pause').hidden=false}");g.screenshot(path='out/ui_pause.png')
    E("()=>{document.getElementById('pause').hidden=true;G.J.entree?.fin();for(let i=0;i<10;i++)G.pas(1/60);G.heros.etat='libre';G.J.sc.lancer('melee',G.troupe.x[0],{bref:1,n:1})}")
    E('''async()=>{for(let i=0;i<75;i++){G.pas(1/60);G.pas(1/60);G.rendre();while(G.enr.enc.encodeQueueSize>2)await new Promise(r=>setTimeout(r,3))}G.enr.fort('parade',5,1,.2)}''')
    g.keyboard.press('KeyV');g.wait_for_timeout(300);print('visible',E("!document.getElementById('montage').hidden"))
    g.wait_for_function("!document.getElementById('mdl').disabled||/échoué|matière|coupé/.test(document.getElementById('mtx').textContent)",timeout=60000,polling=300);g.wait_for_timeout(900);print(E("document.getElementById('mtx').textContent"));g.screenshot(path='out/ui_montage.png')
    with g.expect_download() as d:g.click('#mdl')
    print(d.value.suggested_filename);g.click('#mx');print(E("[document.getElementById('montage').hidden,document.getElementById('mvid').src]"),g.err)
