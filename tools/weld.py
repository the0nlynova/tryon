import json,base64,numpy as np
from collections import Counter
o=json.load(open('/tmp/shirt_raw_orig.json'))
N=np.frombuffer(base64.b64decode(o['nrm']),np.float32).reshape(-1,3).copy()
P=np.frombuffer(base64.b64decode(o['pos']),np.float32).reshape(-1,3).copy()
I=np.frombuffer(base64.b64decode(o['idx']),np.uint32).reshape(-1,3)
E=np.sort(np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]),axis=1)
cnt=Counter(map(tuple,E)); Bv=np.array(sorted({v for e,c in cnt.items() if c==1 for v in e}))
Q=P[Bv]; D=np.linalg.norm(Q[:,None]-Q[None],axis=2)
tol=0.5
near=D<tol
# union-find clusters
par=list(range(len(Bv)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
ii,jj=np.nonzero(np.triu(near,1))
for a,b in zip(ii,jj): par[f(a)]=f(b)
groups={}
for k in range(len(Bv)): groups.setdefault(f(k),[]).append(k)
moved=0
for g in groups.values():
    if len(g)>1:
        m=Q[g].mean(0); P[Bv[g]]=m; moved+=len(g); n=N[Bv[g]].sum(0); n/=np.linalg.norm(n)+1e-9; N[Bv[g]]=n
print('boundary verts',len(Bv),'welded',moved,'groups>1',sum(len(g)>1 for g in groups.values()))
o['nrm']=base64.b64encode(N.astype(np.float32).tobytes()).decode()
o['pos']=base64.b64encode(P.astype(np.float32).tobytes()).decode()
json.dump(o,open('/tmp/shirt_raw.json','w'))
