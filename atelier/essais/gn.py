# coups sur la nuque, puis scènes sur un golem
from ge import *
with sync_playwright() as p:
    for nom in sys.argv[1:]:
        g=ouvrir(p,nom,480,320);g.add_style_tag(content='#hud{display:none}');E=g.evaluate;R=[]
        E('''()=>{const h=G.heros;for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}h.raz();const q=window.Q=G.naitre('s',0,0,true);q.naissance=9;q.cap=0;q.att=99;q.pv=q.pv0=9e3;G.pas(1/60);h.juche={k:q,t:1,T:.2,p0:h.pos.clone(),a:0,r:0,taille:0,ts:9};q.monte=h;q.tmonte=-99;h.air=true;G.J.camCap=.5;av(.6);window.pv0=q.pv}''')
        for i in range(4):
            E("cmd('coup')");
            for k in range(4):E('av(.1)');R.append(vue(g,f'{nom} nuque {i} {k}'))
            E('av(.15)')
        print(nom,'nuque',E('[Q.pv,G.heros.juche?.n]'))
        for q in ('contre:1','descente','assaut:1','exec:0:g','exec:1:g','exec:2:g'):
            a=q.split(':');T=[];print(scene(g,nom,a[0],int(a[1]) if len(a)>1 else 0,len(a)>2,T,.13));R+=T[1:-1][::2][:8]+[T[-1]]
        print(g.err);planche(R,9,f'out/gn_{nom}.jpg');g.close()
