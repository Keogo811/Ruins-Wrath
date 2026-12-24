# L'adversaire : un homme changé en statue, drapé et fissuré.
from kit import *
from corps import *
b=homme(.6,.15,ech=.985,jambes=1.05);J=b.J;l=b.lk;hc=b.hc;yb=J['root'][1]+.05
V,F=b.region(np.ones(len(b.V),bool),.002,[],None);V,F=bl(V,F,[dec(.42)]);b.add(V,F,'pierre','auto',1,50)
at=anneau(b,yb,.012,.04,.012,'pierre2','root');wj=jupe(b,yb,.9,.5)
drape(b,at,yb,0,360,lambda u:.52+.05*math.sin(u*7),lambda q,a:.012+.07*q,lambda i,q:.013*q**.6*(math.sin(i*2*math.pi*15)+.5*math.sin(i*2*math.pi*7+q*3)),'pierre2',wj,90,8,t=.006)
pts=crv([(.17,J['neck01'][1]-.05,-.10),(.13,J['neck01'][1]+.0,.02),(.03,J['spine01'][1]-.02,.185),(-.12,yb+.13,.17),(-.17,yb+.03,.05)],16);pts2=[]
for p in pts:
    d=nz(A([p[0],0,p[2]]));h=b.bvh.ray_cast(Vector((0,p[1],.01)),Vector(d));pts2.append(A(h[0])+d*.012 if h[0] and h[3]<.24 else p)
V,F=sweep(gaussian_filter(A(pts2),(1,0)),.055,.010,8,up=nz(A(pts2)*A([1,0,1])));b.add(V,F,'pierre2','auto',1,60)
for i in range(22): # couronne de laurier
    a=i/22*2*math.pi
    if abs(math.cos(a))>.0:
        p=hc+A([math.sin(a)*.092,.052+.012*math.cos(a),math.cos(a)*.118-.004]);v,f=slab([(0,-.018),(.008,0),(0,.022),(-.008,0)],.004,[]);b.add(place(v,p,z=(math.sin(a),.2,math.cos(a)),y=(math.cos(a)*.8,.5,-math.sin(a)*.8)),f,'pierre2','head',1,30)
M_=dict(pierre=dict(c='#8d8778',r=.95,k='tissu'),pierre2=dict(c='#7b7568',r=.95,k='tissu',ds=True))
if __name__=='__main__':b.export('out/statue.glb',M_)
