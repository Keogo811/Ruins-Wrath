from rq import *
with sync_playwright() as p:
    g=recit(p,1920,1080);E=g.evaluate;E('window.setTimeout=()=>0');E("document.getElementById('jouer').click()");g.wait_for_timeout(300);E(BOT);E('av(1);G.recit.passer();av(.3)')
    aller(E,'terrasse');E('()=>{G.heros.pos.z=184.5;av(.1)}');E('av(6.9)');E("document.body.classList.remove('cine');document.getElementById('hud').hidden=true")
    E('()=>{const f=G.recit.fa;f.montrer("debout",G.heros.pos.clone().add({x:.95,y:0,z:.25}),0);for(let i=0;i<60;i++)f.maj(.05);const c=G.cam;c.position.set(2.0,5.55,184.4);c.fov=60;c.updateProjectionMatrix();c.lookAt(1.9,9.6,196);G.m.U.vie.value=.55;const st=document.createElement("style");st.textContent="body>*:not(canvas):not(:has(canvas)){display:none!important}";document.head.append(st);G.rendre()}')
    im=Image.open(io.BytesIO(g.screenshot(type='png'))).convert('RGB');im.save('jeu/img/accueil.jpg',quality=86);print(g.err)
