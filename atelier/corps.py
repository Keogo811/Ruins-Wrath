from kit import *
M='macrodetails/'
def homme(mus=.8,h=.35,ech=1.,jambes=1.,mains=1.):
    t={M+'caucasian-male-young':1,M+'universal-male-young-maxmuscle-averageweight':mus,M+'universal-male-young-averagemuscle-averageweight':1-mus,M+'height/male-young-maxmuscle-averageweight-maxheight':h,M+'proportions/male-young-maxmuscle-averageweight-idealproportions':.7}
    def mod(V,J):
        for e in'LR':
            w,f=J(V,'wrist.'+e),0;f=nz(J(V,'wrist.'+e)-J(V,'lowerarm01.'+e));d=(V-w)@f;m=(np.linalg.norm(V-w,axis=1)<.30)&(d>-.02);V=np.where(m[:,None],w+(V-w)*(1+(mains-1)*ss(-.02,.03,d))[:,None],V)
        hip=J(V,'upperleg01.L')[1];y=V[:,1];V[:,1]=np.where(y<hip,hip+(y-hip)*jambes,y);return V*ech
    return Body(t,mod)
def femme(talon=40.):
    t={M+'asian-female-young':1,M+'universal-female-young-averagemuscle-minweight':.75,M+'universal-female-young-averagemuscle-averageweight':.25,M+'height/female-young-averagemuscle-minweight-maxheight':.25,M+'proportions/female-young-averagemuscle-minweight-idealproportions':1.}
    def mod(V,J): # jambes allongées, taille marquée, pied cambré sur talon
        n=13380;y0=V[:n,1].min();H=V[:n,1].max()-y0;hip=y0+H*.5;y=V[:,1].copy();V[:,1]=np.where(y<hip,hip+(y-hip)*1.17,y)
        V[:,0]-=np.sign(V[:,0])*.016*ss(.05,.14,np.abs(V[:,0]))*ss(y0+H*.60,y0+H*.72,V[:,1]);w=np.exp(-((V[:,1]-(y0+H*.60))/(.075))**2);V[:,0]*=1-.17*w*(np.abs(V[:,0])<.2);hj=J(V,'upperleg01.L')[1];w2=np.exp(-((V[:,1]-(hj+.015))/np.where(V[:,1]>hj+.015,.075,.17))**2)*(np.abs(V[:,0])<.26);V[:,0]*=1+.155*w2;V[:,2]=np.where(V[:,2]<0,V[:,2]*(1+.16*w2),V[:,2]);y0=V[:n,1].min()
        for s_ in(1,-1):
            sd=V[:,0]*s_>.0;f=sd&(V[:,1]<y0+.16);q=V[f];an=A([np.median(V[f&(V[:,1]>y0+.09)][:,0]),y0+.085,np.median(V[f&(V[:,1]>y0+.09)][:,2])])
            def pitch(P,c,a):
                a=np.radians(a);d=P-c;return np.stack([P[:,0],c[1]+d[:,1]*np.cos(a)-d[:,2]*np.sin(a),c[2]+d[:,1]*np.sin(a)+d[:,2]*np.cos(a)],1)
            z1=q[:,2].max();ball=A([an[0],y0+.012,z1-.062]);k=1-ss(y0+.075,y0+.140,q[:,1])
            toe=pitch(q,ball,-talon);b=ss(ball[2]-.012,ball[2]+.012,q[:,2])[:,None];q2=q*(1-b)+toe*b;q3=pitch(q2,an,talon);V[f]=q+(q3-q)*k[:,None]
        return V
    b=Body(t,mod)
    # torse lissé : une seconde peau, pas une anatomie
    N=[set() for _ in b.V]
    for f in b.F:
        for i in range(len(f)):N[f[i]].add(f[i-1]);N[f[i-1]].add(f[i])
    yk=b.J['neck01'][1];yr=b.J['upperleg01.L'][1];m=(b.V[:,1]<yk-.03)&(b.V[:,1]>yr-.14)&(sum(b.W[:,b.idx[k]] for k in('root','spine05','spine03','spine01','upperleg01.L','upperleg01.R','clavicle.L','clavicle.R'))>.7);I=np.where(m)[0];NB=[list(N[i]) for i in I]
    for _ in range(14):b.V[I]=b.V[I]*.35+.65*A([b.V[q].mean(0) for q in NB])
    b.N=normals(b.V,b.F);b.tree=cKDTree(b.V);b.bvh=BVHTree.FromPolygons([tuple(v) for v in b.V],b.F);return b
def fillette(ech=1.):
    """La petite soeur : un corps d'enfant, toujours couvert ; il ne sert que de mannequin aux vêtements."""
    t={M+'caucasian-female-child':1,M+'universal-female-child-averagemuscle-averageweight':.35,M+'universal-female-child-averagemuscle-minweight':.65,M+'height/female-child-averagemuscle-averageweight-maxheight':.25}
    def mod(V,J):
        h=J(V,'upperleg01.L')[1];y=V[:,1];V[:,1]=np.where(y<h,h+(y-h)*1.07,y);return V*ech
    return Body(t,mod)
if __name__=='__main__':
    for n,b in(('h',homme()),('f',femme())):
        print(n,'taille',b.V[:,1].max(),'tête',b.hc,b.hh,b.hb,b.hand['R'])
        V,F=b.region(np.ones(len(b.V),bool),0.,[]);b.add(V,F,'peau');b.export(f'out/{n}.glb',{'peau':dict(c='#b9a89c',r=.6)})
