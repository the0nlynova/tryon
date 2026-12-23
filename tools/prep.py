import json,base64,numpy as np
o=json.load(open('/tmp/shirt_raw.json'))
P=np.frombuffer(base64.b64decode(o['pos']),np.float32)
N=np.frombuffer(base64.b64decode(o['nrm']),np.float32)
UV=np.frombuffer(base64.b64decode(o['uv']),np.float32)
I=np.frombuffer(base64.b64decode(o['idx']),np.uint32)
assert I.max()<65536
e=lambda a: base64.b64encode(a.tobytes()).decode()
d={'pos':e(P.astype(np.float32)),'nrm':e(np.clip(np.round(N*127),-127,127).astype(np.int8)),'uv':e(np.round(UV*65535).clip(0,65535).astype(np.uint16)) if UV.min()>=0 and UV.max()<=1 else None,'idx':e(I.astype(np.uint16)),'w':o['w']}
print('uv range',UV.min(),UV.max())
if d['uv'] is None: d['uv']=e(UV.astype(np.float32)); d['uvf']=1
for n in ('diffuse','bump'): d[n]='data:image/jpeg;base64,'+base64.b64encode(open(f'/tmp/up/{n}.jpg','rb').read()).decode()
open('/home/user/tryon/shirt_data.js','w').write('const SHIRT='+json.dumps(d)+';')
import os; print(os.path.getsize('/home/user/tryon/shirt_data.js'))
