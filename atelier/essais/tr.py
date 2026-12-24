from essai import *
import numpy as np
qui=sys.argv[1:] or ['kitsune','brother']
with sync_playwright() as p:
    for n in qui:
        g=ouvrir(p,n,330,330);E=g.evaluate
        for lab,keys in (('marche',['KeyW']),('course',['KeyW','ShiftLeft'])):
            r=E('''(keys)=>{for(const q of G.EN){q.vivant=false;q.g.visible=false}G.vagueA(0);G.J.ecole={ok:0,contre:9,fini:1,rythme:1};const h=G.heros;h.raz();h.pos.set(0,0,-13);G.J.camCap=0;for(const k of keys)G.e.bas.add(k);const L=[];for(let i=0;i<60;i++){h.pos.z=Math.min(h.pos.z,-13);for(const q of G.EN){q.vivant=false;q.g.visible=false}G.pas(1/60)}
              const O=['root','spine01','head','foot_L','foot_R','lowerleg01_L','lowerleg01_R','wrist_L','wrist_R'];for(let i=0;i<120;i++){for(const q of G.EN){q.vivant=false;q.g.visible=false}G.pas(1/60);const o=[];for(const k of O){const v=h.os(k);o.push(v.x-h.pos.x,v.y,v.z-h.pos.z)}const c=G.cam.position;o.push(c.x-h.pos.x,c.y,c.z-h.pos.z);L.push(o)}for(const k of keys)G.e.bas.delete(k);return L}''',keys)
            A=np.array(r);D=A[2:]-2*A[1:-1]+A[:-2];noms=['root','spine01','head','foot_L','foot_R','knee_L','knee_R','wrist_L','wrist_R','cam']
            print(n,lab)
            for i,k in enumerate(noms):
                q=A[:,i*3:i*3+3];d=D[:,i*3:i*3+3]*1000;print(f"  {k:8s} amplitude mm {np.round(np.ptp(q,0)*1000).astype(int)}  à-coup max mm/im² {np.round(np.abs(d).max(0),1)}  moyen {np.round(np.abs(d).mean(0),2)}")
            np.save(f'out/tr_{n}_{lab}.npy',A)
        g.context.browser.close()
