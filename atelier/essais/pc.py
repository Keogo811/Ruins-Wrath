# contournement : trajets au hasard, combien n'arrivent jamais
from essai import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',360,340)
    print(g.evaluate('''()=>{const m=G.J.monde;let s=11;const R=()=>(s=(s*16807)%2147483647)/2147483647,pt=()=>{const a=R()*6.283,r=Math.sqrt(R())*29,v=G.heros.pos.clone().set(Math.sin(a)*r,0,Math.cos(a)*r);m.pousser(v,.5);return v};let ko=[],t0=0,N=1500;for(let i=0;i<N;i++){const a=pt(),b=pt(),de=[a.x,a.z].map(x=>+x.toFixed(1));let t=0,cap=0,dev=null;for(;t<40;t+=1/60){if(Math.round(t*60)%9==0)dev=m.chemin(a,b);const D=Math.hypot(b.x-a.x,b.z-a.z);if(D<1.6)break;const c=dev?dev.cap:Math.atan2(b.x-a.x,b.z-a.z);let d=(c-cap)%6.2832;if(d>Math.PI)d-=6.2832;if(d<-Math.PI)d+=6.2832;cap+=d*.08;a.x+=Math.sin(cap)*.05;a.z+=Math.cos(cap)*.05;m.pousser(a,.31)}t0+=t;if(t>=40)ko.push([de,[b.x,b.z].map(x=>+x.toFixed(1)),[a.x,a.z].map(x=>+x.toFixed(1))].join(' > '))}return JSON.stringify([ko.length,N,t0/N,ko.slice(0,14)])}'''))
