# une vie prise pour de vrai : agenouillé, achevé, il se relève. vie.py codes sortie heros [decor]
from essai import *
codes,out,her=sys.argv[1:4];dec=sys.argv[4] if len(sys.argv)>4 else 'cirque'
with sync_playwright() as p:
    g=ouvrir(p,her,480,270);E=g.evaluate;g.add_style_tag(content='#pause{display:none!important}')
    for c in codes:
        R=[]
        E("""async([h,c,d])=>{G.decor(d);await G.choisir(h,c);G.pauser();G.reprendre()}""",[her,c,dec])
        for k in range(100):
            if E("()=>{av(.05);return !!G.J.entree}"):break
        E("()=>{G.J.entree?.fin();av(1.2);const k=window.K_=G.EN.find(q=>q.vivant&&q.tp);if(!k.sceau)k.sceau=1;const h=G.heros;h.pv=100;k.pv=1;k.tomber(G.J);av(.6);const d=k.tp.clone().sub(h.pos).setY(0),l=d.length();h.pos.addScaledVector(d,(l-3.5)/l);av(.1);cmd('special')}")
        T=''
        for i in range(42):
            s=E("()=>[G.heros.etat[0]+G.heros.etat[1],K_.etat,G.J.entree?'E':'-',G.J.prise?'P':'-',document.body.classList.contains('plan')?'B':'-'].join(' ')")
            if i>4 and i%1==0:R.append(vue(g,f'{c}{i*.2:.1f} {s}'))
            T+=s+' | ';E("()=>{G.heros.pv=100;av(.2)}")
        planche(R,7,f'out/{out}_{c}.jpg');print(c,T,g.err[:3])
    g.context.browser.close()
