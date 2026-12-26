# découpage de la seconde bande-annonce. durée en mesures à 178 à la noire (Ira)
M=240/178
PLANS={}
def plan(n,mes,js,g=1):PLANS[n]=(mes*M,g,'async()=>{const{V,PI,l,mix}=Z;'+js+'}')
CARTE="Z.a(.0,()=>{Z.J.enc=.10});const nom=(h,k)=>{Z.carte(`<div class=n style='--k:${k}'><i></i>${h}</div>`)};"
camp=lambda n,mes,etape,t0,js='':plan(n,mes,f"await Z.camp('{etape}',{t0});"+js)
# I. le vide
camp('a1',2,'v1c',5.75)
camp('a2',2,'v1c',16.8)
# II. deux mondes
camp('b1',1.5,'navire',1.6)
camp('b2',1,'navire',6.4)
camp('b3',2,'bete',2.4)
camp('b4',1.5,'bete',14.6)
camp('b5',1,'d1c',.95)
camp('b6',1,'m1c',9.4)
# III. trois combattants
plan('c1',1,CARTE+"""await Z.prendre('brother','rempart');const h=Z.h;Z.heros(0,0,PI+.5);nom('Brother','#c0202a');Z.frame=t=>{h.corps.vent=2.2;G.e.tir=t>.5&&t<.8};for(let i=0;i<90;i++){h.pos.set(0,0,0);pasV()}
 Z.J.camCap=PI+.5;Z.cam(t=>{const k=t/1.35;return[1.05-.3*k,.62+.1*k,-2.25+.25*k,.42,1.32,0,38,-.04+.03*k]})""")
plan('c2',1.5,"""await Z.prendre('brother','rempart');const h=Z.h;Z.heros(0,-3,0);const q=Z.mob('s',0,-1.7,{cap:PI,faible:1});Z.mob('s',4,4,{cap:PI,fige:1});Z.mob('t',-4,5,{cap:PI,fige:1});for(let i=0;i<70;i++){h.pos.set(0,0,-3);h.cap=0;h.inv=9;pasV()}Z.exec(q,'exec',12);for(let i=0;i<24;i++)pasV()""")
plan('c3',1,CARTE+"""await Z.prendre('kitsune','lycoris');const h=Z.h;Z.heros(0,2,PI);nom('Red<br>Kitsune','#d02a36');Z.marche(1);Z.frame=()=>{Z.J.camCap=PI;h.corps.vent=1.6};h.cap=PI;for(let i=0;i<100;i++)pasV();Z.cam(t=>{const k=t/1.35;return[h.pos.x+.55,.55,h.pos.z-2.6,h.pos.x+.38,1.42,h.pos.z,36,.03]})""")
plan('c4',1,"""await Z.prendre('kitsune','lycoris');const h=Z.h;Z.heros(0,-8.5,0);for(let i=0;i<70;i++)pasV();h.pos.set(0,0,-8.5);h.cap=0;for(const[x,z]of[[.2,-5.1],[-.5,-2.3],[.7,-.1]]){const q=Z.mob('f',x,z,{cap:PI,fige:1});q.pv=q.pv0=30}Z.a(.02,()=>cmd('special'));Z.a(.62,()=>{h.fureur=100;cmd('special')});let zs=-7.3;Z.cam(t=>{zs+=(h.pos.z+.7-zs)*.13;return[-4.0+.2*t,.7,zs*.8-1,h.pos.x*.5,1.2,zs,50,.05]})""")
plan('c5',1.5,"""await Z.prendre('kitsune','lycoris');const h=Z.h;Z.heros(0,-3,0);const q=Z.mob('f',0,-1.3,{cap:PI,faible:1});Z.mob('f',4.5,3,{cap:PI,fige:1});for(let i=0;i<70;i++){h.pos.set(0,0,-3);h.cap=0;h.inv=9;pasV()}Z.exec(q,'exec',12);for(let i=0;i<20;i++)pasV()""")
plan('c6',1,CARTE+"""await Z.prendre('cuman','ruines');const h=Z.h;Z.heros(0,0,PI-.45);nom('Rogue<br>Cuman','#c07a2c');Z.frame=()=>{h.corps.vent=1.8;h.pos.set(0,0,0)};for(let i=0;i<90;i++){h.pos.set(0,0,0);pasV()}Z.a(.5,()=>cmd('coup'));Z.cam(t=>{const k=t/1.35;return[.2-.35*k,.40,-2.5+.2*k,.52,1.38,0,40,.05]})""")
plan('c7',1.5,"""await Z.prendre('cuman','ruines');const h=Z.h;Z.heros(0,-3,0);const q=Z.mob('s',0,-1.7,{cap:PI,faible:1});const w=Z.mob('s',.8,8,{cap:PI,fige:1});w.pv=w.pv0=30;for(let i=0;i<70;i++){h.pos.set(0,0,-3);h.cap=0;h.inv=9;pasV()}Z.exec(q,'exec',12);for(let i=0;i<20;i++)pasV()""")
geant=lambda n,mes,p,dec,i,av:plan(n,mes,f"""await Z.prendre('{p}','{dec}');const h=Z.h;Z.heros(0,-7,0);const q=Z.mob('s',0,-1,{{geant:1,cap:PI,faible:1}});for(let i=0;i<10;i++)pasV();h.choixG={i};h.executer(q,Z.J);for(let i=0;i<{int(av*60)};i++)pasV()""")
geant('d1',2.5,'brother','rivage',7,1.25)
geant('d2',1.5,'cuman','lycoris',8,1.05)
geant('d3',1.5,'kitsune','ruines',8,.55)
plan('d4',1,"""await Z.prendre('brother','nef');const h=Z.h;Z.heros(0,-3,0);const q=Z.mob('e',0,-1.6,{cap:PI,faible:1});for(let i=0;i<70;i++){h.pos.set(0,0,-3);h.cap=0;h.inv=9;pasV()}h.executer(q,Z.J);for(let i=0;i<40;i++)pasV()""")
plan('d5',1,"""await Z.prendre('brother','rempart');const h=Z.h;Z.heros(0,-9,0);h.inv=99;const{Phalange}=await import('/jeu/src/phalange.js');window.PH=new Phalange(Z.J,0,7,21,7);for(let i=0;i<190;i++){h.pos.set(0,0,-9);h.inv=9;pasV()}Z.frame=()=>{h.inv=9;h.pos.set(0,0,-9)};const c=()=>{let x=0,z=0,n=0;for(const p of Z.J.foule.pantins)if(p.vivant){x+=p.pos.x;z+=p.pos.z;n++}return[x/n,z/n]};Z.cam(t=>{const[x,z]=c();return[x-3.6+.9*t,.75,z-7.4,x+.2,1.25,z,42,.03]})""")
# IV. la glace
camp('e1',3,'w1c',8.45)
camp('e2',2,'w1c',12.85)
camp('e3',2,'w1c',19.95)
camp('e4',1,'x1c',5.35)
# V. en jeu, avec l'interface
PLANS['f1']=(14*M,1,'JEU')
# VI. l'oeil
camp('g1',1.5,'x1c',7.75)
camp('g2',1.5,'x2c',6.75)
plan('g3',2,"""await Z.camp('x2',2.4);const J=Z.J,h=Z.h,[a,b]=J.mains;J.sc.en=null;h.raz();h.pos.set(0,0,-424);h.cap=J.camCap=PI;a.naitre(4,-434);b.naitre(-7,-440);a.naissance=b.naissance=9;a.att=b.att=99;for(let i=0;i<30;i++){a.att=b.att=99;h.pos.set(0,0,-424);pasV()}a.pos.set(1.5,0,-428);a.plier(J);h.fureur=100;for(let i=0;i<20;i++){a.att=b.att=99;pasV()}cmd('special');for(let i=0;i<8;i++)pasV();Z.frame=()=>{a.att=b.att=99;h.pv=100}""")
plan('g4',1,"""await Z.prendre('kitsune','nef');const h=Z.h;Z.heros(0,-8,0);const q=Z.mob('k',0,9,{surgir:1});q.cap=PI;Z.frame=()=>{q.naissance=.2;q.cap=PI;h.g.visible=false;h.inv=9;q.corps.vent=1.4};for(let i=0;i<90;i++)pasV();Z.cam(t=>{const k=l(t/1.4);return[mix(-1.0,-.5,k),mix(.45,.75,k),mix(2.4,4.4,k),0,mix(2.2,2.3,k),9,mix(46,40,k),mix(-.04,0,k)]})""")
plan('g5',1.5,"""await Z.prendre('kitsune','rivage');const h=Z.h,m=Z.J.maree;Z.heros(0,-6,0);m.naitre(340);for(let i=0;i<170;i++){h.inv=9;h.pos.set(0,0,-6);pasV()}Z.J.vue=0;m.lever(Z.J,h,1);for(let i=0;i<112;i++){h.pos.set(0,0,-6);h.cap=0;h.inv=9;pasV()}h.inv=0;Z.frame=t=>{h.pv=100;Z.parer(.16);if(t>1.1&&!Z.sp){Z.sp=1;cmd('special')}};Z.cam(t=>{const k=l(t/3);return[h.pos.x*.6+mix(3.4,4.4,k),mix(.7,1.7,k),h.pos.z*.7-1.2-mix(3,4.6,k),h.pos.x*.8,1.5,h.pos.z*.8+2,54,-.03]})""")
geant('g6',1.5,'cuman','rempart',9,1.05)
geant('g7',1,'kitsune','lycoris',9,2.38)
# VII. fin
camp('h1',1.5,'x3c',12.75)
PLANS['h2']=(5*M,1,'TITRE')

# images entières sans dérive : chaque plan finit sur l'image la plus proche de la mesure
_c=0
for _n,(_d,_g,_j) in list(PLANS.items()):
    _a=round(_c*30);_c+=_d;PLANS[_n]=((round(_c*30)-_a)/30,_g,_j)
