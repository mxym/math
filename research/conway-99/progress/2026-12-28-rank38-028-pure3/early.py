"""Reproduce the whole 30-vertex stage. Requires Python 3.10+ and a C++17 compiler; no solver."""
from pathlib import Path
import base64,gzip,hashlib,json,os,subprocess,sys,tempfile,lzma
from collections import defaultdict
E=3
EXPECTED=(8143,10102,4151,9754,348)
def freeze_row(b):return ' '.join(map(str,b))
def unpack(blob):
 raw=lzma.decompress(blob);at=6
 assert raw[:6]==b'C99Q3\x01'
 def number(signed=False):
  nonlocal at
  x=k=0
  while True:
   v=raw[at];at+=1;x|=(v&127)<<k;k+=7
   if v<128:break
   assert k<=70
  return (-(x//2)-1 if x&1 else x//2) if signed else x
 def path():
  nonlocal at
  r=[]
  for _ in range(number()):
   b=raw[at];at+=1
   r.append([8+(b>>4),22+((b>>1)&7),b&1])
  return r
 out=[]
 for _ in range(number()):
  gid=number();cells=number();tree=[]
  for _ in range(number()):
   p=path();lo=number(True);mask=int.from_bytes(raw[at:at+59],'little');at+=59
   assert mask>>465==0
   w=[number(True) if (mask>>j)&1 else 0 for j in range(465)]
   # Upper total < 69 * minimum column.  Restore standard two strictly signed price margins.
   tree.append([p,[1-138*lo]+[138*v for v in w]])
  out.append({'gid':gid,'cells':cells,'tree':tree,'unpriced':[path() for _ in range(number())]})
 assert at==len(raw);return out

def replay(tmp,emit=False):
 root=Path(__file__).resolve().parent;num_pre,num_boards,num_prices,discharged,residuals=EXPECTED
 def build(src,name):
  target=Path(tmp)/name
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(root/src),'-o',str(target)],check=True)
  return target
 enumer=build('enumerate.cpp','enum');vprice=build('check_prices.cpp','prices')
 src=subprocess.run([str(enumer),str(E)],text=True,check=True,stdout=subprocess.PIPE)
 prefixes=[tuple(map(int,l.split()[1:])) for l in src.stdout.splitlines()]
 assert len(prefixes)==len(set(prefixes))==num_pre
 ix={p:i for i,p in enumerate(prefixes)};by=defaultdict(list)
 with subprocess.Popen([str(enumer),str(E),'solve'],stdout=subprocess.PIPE,text=True) as proc:
  for l in proc.stdout:
   b=tuple(map(int,l.split()[1:]));f=255<<8;g=255<<22
   k=tuple(x&(~g if 8<=i<16 else ~f if i>=22 else -1) for i,x in enumerate(b))
   by[ix[k]].append(b)
  assert proc.wait()==0
 assert sum(map(len,by.values()))==sum(len(set(bs)) for bs in by.values())==num_boards
 blob=base64.b64decode(b''.join(f.read_bytes() for f in sorted(root.glob('prices.b64.*'))))
 table=unpack(blob);assert set(by)=={item['gid'] for item in table} and len(table)==len(by)
 rem=[];tot=0
 with subprocess.Popen([str(vprice)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
  for item in table:
   bs=by[item['gid']];cover=[0]*len(bs);assert len(bs)==item['cells']
   def pick(path):
    assert all(8<=i<16 and 22<=j<30 and v in (0,1) for i,j,v in path)
    ids=[h for h,b in enumerate(bs)if all((b[i]>>j)&1==v for i,j,v in path)]
    assert ids
    for h in ids:cover[h]+=1
    return ids
   for path,q in item['tree']:
    assert len(q)==466 and all(type(x)is int for x in q)
    ids=pick(path);tot+=1
    proc.stdin.write(str(len(ids))+' '+' '.join(map(str,q))+'\n'+''.join(freeze_row(bs[h])+'\n'for h in ids))
   for path in item['unpriced']:rem.extend(bs[h]for h in pick(path))
   assert min(cover)==max(cover)==1
  proc.stdin.close();counts=list(map(int,proc.stdout.read().split()));assert proc.wait()==0
 assert tot==num_prices and counts[:2]==[tot,discharged] and counts[3]>0 and counts[4]>0 and len(rem)==len(set(rem))==residuals
 content=''.join(freeze_row(b)+'\n' for b in sorted(rem)).encode();digest=hashlib.sha256(content).hexdigest()
 assert digest==json.loads((root/'checkpoint.json').read_text())['remaining_sha256']
 print('PASS: integer prices/boards/relaxed columns/minimum margins',*counts,'; remaining',len(rem),digest)
 if emit:Path(emit).write_bytes(content)
 return rem
if __name__=='__main__':
 assert len(sys.argv)<=2
 with tempfile.TemporaryDirectory()as t:replay(t,sys.argv[1] if len(sys.argv)==2 else False)

