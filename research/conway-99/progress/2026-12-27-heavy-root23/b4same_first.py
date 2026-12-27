"""The double-arrow first layer at a common full square. Zhang, Yongxian."""
from pathlib import Path
import base64,gzip,json,sys,hashlib
src=Path(__file__).with_name('b4_opposite.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='a40c6f32c1cb1d3114199acda8ca34763230921f74c8a7ceda132aff99040d39'
exec(src.decode().split('raw=Path(')[0])
files=sys.argv[1:] or sorted(Path(__file__).parent.glob('b4same-stage1-*.part'))
data={}
for enc in b''.join(Path(s).read_bytes()for s in files).split():
 kind,x,y,j,h,cs,rem=json.loads(gzip.decompress(base64.b64decode(enc)))
 k=tuple(x),tuple(y),j;assert kind=='same' and k not in data;data[k]={'h':h,'c':cs,'r':rem}
hist=Counter();used=set();count=cases=0; out=[]
for kind,x,y,j,boards in Bcases():
 if kind!='same':continue
 cases+=1;count+=len(boards)
 if boards:
  k=x,y,j;used.add(k);hist+=stage(x,y,boards,data[k]);out.extend((list(x),list(y),v)for v in data[k]['r'])
assert used==set(data) and cases==10 and len(used)==5 and count==719
from collections import Counter as C0
manifest=json.loads(Path(__file__).with_name('b4same-residual-114.json').read_text())
assert C0(json.dumps(t,separators=(',',':'))for t in out)==C0(json.dumps([x,y,s],separators=(',',':'))for x,y,ss in manifest for s in ss)
assert hist=={'PRE':418,'empty':164,'LP2':23,'feasible':114}
print('PASS: 10 root pairs, 5 nonempty; 719 = 164 empty + 418 ordinary prices + 23 triple prices + 114 residual.')
