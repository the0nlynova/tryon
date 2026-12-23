import json,base64,numpy as np
o=json.load(open('/tmp/shirt_raw.json'))
P=np.frombuffer(base64.b64decode(o['pos']),np.float32).reshape(-1,3)
I=np.frombuffer(base64.b64decode(o['idx']),np.uint32).reshape(-1,3)
n=len(P)
# components by triangle connectivity
par=np.arange(n)
def f(x):
    r=x
    while par[r]!=r: r=par[r]
    while par[x]!=r: par[x],x=r,par[x]
    return r
for a,b,c in I:
    ra,rb,rc=f(a),f(b),f(c); par[rb]=ra; par[f(rc)]=ra
roots=np.array([f(i) for i in range(n)])
w=np.zeros(n)
for r in np.unique(roots):
    m=roots==r; c=P[m].mean(0)
    print('comp',m.sum(),c.round(1))
    if abs(c[0])>22: w[m]=1
# adjacency incl. welded duplicates
key={}
for i,p in enumerate(map(tuple,np.round(P,4))): key.setdefault(p,[]).append(i)
dup=[g for g in key.values() if len(g)>1]
E=np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]])
src=np.concatenate([E[:,0],E[:,1]]); dst=np.concatenate([E[:,1],E[:,0]])
for g in dup:
    for a in g:
        for b in g:
            if a!=b: src=np.append(src,a); dst=np.append(dst,b)
deg=np.bincount(src,minlength=n).astype(float)
for it in range(45):
    acc=np.bincount(src,weights=w[dst],minlength=n)
    w=0.5*w+0.5*acc/np.maximum(deg,1)
for g in dup: w[g]=w[g].mean()
print('w stats',(w>0.01).sum(),(w>0.99).sum())
o['w']=base64.b64encode(np.round(w*255).astype(np.uint8).tobytes()).decode()
json.dump(o,open('/tmp/shirt_raw.json','w'))
