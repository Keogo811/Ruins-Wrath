import json,base64,numpy as np
from scipy.spatial import cKDTree
b=json.load(open('/home/claude/perso/foule/brut.json'));F=lambda n:np.frombuffer(base64.b64decode(b['R'][n]['p']),'<f4').reshape(-1,3)
Q=np.hstack([F('guet'),F('f2'),F('long')]);t=cKDTree(Q);r=np.arange(len(Q))
def f(i):
    while r[i]!=i:r[i]=r[r[i]];i=r[i]
    return i
for a,c in t.query_pairs(.004):
    a,c=f(a),f(c)
    if a!=c:r[max(a,c)]=min(a,c)
r=np.array([f(i) for i in range(len(r))],'<u4');print(len(r),len(set(r)));json.dump(base64.b64encode(r.tobytes()).decode(),open('/home/claude/perso/foule/soude.json','w'))
