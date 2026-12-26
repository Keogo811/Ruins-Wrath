# Poser un corps MakeHuman avant de l'habiller : rotations par os, peau liée.
from corps import *
def poser(b,rots,racine=None):
    """rots : {os: [(axe, degrés), …]} dans le repère monde, du parent vers l'enfant."""
    n=len(b.names);G=np.tile(np.eye(4),(n,1,1));H=[A(h) for h in b.head]
    def R4(ax,d,c):
        M_=np.eye(4);a=math.radians(d);k=nz(A(ax,float));K=A([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);r=np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K;M_[:3,:3]=r;M_[:3,3]=c-r@c;return M_
    for i,nm in enumerate(b.names):
        P=G[b.parent[i]] if b.parent[i]>=0 else (racine if racine is not None else np.eye(4));L=np.eye(4)
        for ax,d in rots.get(nm,[]):L=R4(ax,d,H[i])@L
        # les axes sont donnés dans le repère monde de l'os parent déjà tourné
        G[i]=P@L
    V4=np.c_[b.V,np.ones(len(b.V))];b.V=np.einsum('vi,ijk,vk->vj',b.W/np.maximum(b.W.sum(1,keepdims=True),1e-9),G,V4)[:,:3]
    X=lambda p,i:(G[i]@np.r_[p,1])[:3]
    def os_(n):
        while n not in b.idx:n=[x for x in b.names if n.startswith(x.split('.')[0])][0] if any(n.startswith(x.split('.')[0]) for x in b.names) else 'root'
        return b.idx[n]
    J0=dict(b.J);T0=dict(b.T)
    for nm in b.names:b.J[nm]=X(J0[nm],b.idx[nm]);b.T[nm]=X(T0[nm],b.idx[nm])
    b.head=[X(h,i) for i,h in enumerate(H)];ih=b.idx['head'];b.hc=X(b.hc,ih);b.RH=G[ih][:3,:3];b.G=G
    for e in'LR':
        i=b.idx['wrist.'+e];h=b.hand[e];r=G[i][:3,:3];b.hand[e]=dict(d=r@h['d'],up=r@h['up'],n=r@h['n'],c=X(h['c'],i))
    b.N=normals(b.V,b.F);b.tree=cKDTree(b.V);b.bvh=BVHTree.FromPolygons([tuple(v) for v in b.V],b.F);return b
def tissu(V,F,cible,images=70,masse=.3,raide=8,plie=.4,vent=(0,0,0),fixe=None,ep=.006,sous=0,pas=9):
    """Laisse tomber un drap (V,F) sur `cible` (liste de (V,F)) ; rend le drap posé."""
    sc=bpy.context.scene;obs=[]
    def ob(n,V,F):
        me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(int(i) for i in f) for f in F]);me.validate();o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);obs.append(o);return o
    # Blender : Z en haut. (x,y,z) -> (x,-z,y)
    z=lambda V:np.stack([A(V)[:,0],-A(V)[:,2],A(V)[:,1]],1);iz=lambda V:np.stack([V[:,0],V[:,2],-V[:,1]],1)
    for v,f in cible:
        o=ob('c',z(v),f);m=o.modifiers.new('col','COLLISION');o.collision.thickness_outer=ep;o.collision.cloth_friction=12
    o=ob('d',z(V),F);m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=pas;s.mass=masse;s.tension_stiffness=s.compression_stiffness=raide;s.shear_stiffness=raide*.6;s.bending_stiffness=plie;s.air_damping=1.5;c=m.collision_settings;c.collision_quality=3;c.distance_min=ep;c.use_self_collision=False
    if fixe is not None:
        g=o.vertex_groups.new(name='p');g.add([int(i) for i in np.where(fixe)[0]],1,'REPLACE');s.vertex_group_mass='p';s.pin_stiffness=5
    if any(vent):
        bpy.ops.object.effector_add(type='WIND');w=bpy.context.object;w.field.strength=np.linalg.norm(vent);d=Vector((vent[0],-vent[2],vent[1]));w.rotation_mode='QUATERNION';w.rotation_quaternion=d.to_track_quat('Z','Y');obs.append(w)
    m.point_cache.frame_end=images;sc.frame_start=1;sc.frame_end=images
    for i in range(1,images+1):sc.frame_set(i)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());me=e.to_mesh();R=A([v.co[:] for v in me.vertices]);F2=[tuple(p.vertices) for p in me.polygons];e.to_mesh_clear()
    for q in obs:bpy.data.objects.remove(q)
    return iz(R),F2
def grille(x0,x1,z0,z1,y,n,m,f=None):
    X=np.linspace(x0,x1,n);Z=np.linspace(z0,z1,m);V=A([[x,(y if f is None else f(x,z)),z] for x in X for z in Z]);F=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(n-1) for j in range(m-1)];return V,F
