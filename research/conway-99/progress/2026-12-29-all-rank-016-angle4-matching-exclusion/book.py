"""Canonical unsigned/signed LEB128 proof streams, compressed with XZ."""
from pathlib import Path
import os,lzma,hashlib,json,base64,runpy,sys,itertools
D=Path(__file__).resolve().parent
def u(v):
 assert type(v) is int and v>=0
 a=bytearray()
 while v>=128:a.append((v&127)|128);v>>=7
 a.append(v);return bytes(a)
def wgt(w):
 prev=-1;o=u(len(w))
 for i,x in w:
  assert i>prev and x;o+=u(i-prev-1)+u(2*abs(x)-(x<0));prev=i
 return o
def tree(t):
 if t[0]=='s':return u(1)+u(t[1])+u(t[2])+tree(t[3])+tree(t[4])
 assert t[0]=='p';return u(0)+u(t[1])+wgt(t[2])
def write(P,out):
 rows=(P/'actualM0.txt').read_text().splitlines();R=runpy.run_path(str(D/'symmetry.py'))['groups'](rows);groups={}
 for j,k in R.items():groups.setdefault(k,[]).append(j)
 scores={};books=[]
 for orb,G in sorted(groups.items()):
  options=[]
  for j in G:
   val=json.loads((P/'receipts0'/f'{j:05d}.json').read_text());assert val[0]==hashlib.sha256(rows[j].encode()).hexdigest();v=val[2]
   if v[0]=='price':
    cf=P/'cheap0'/f'{j:05d}.json'
    w=min([v[1]]+([json.loads(cf.read_text())]if cf.exists()else[]),key=lambda t:len(wgt(t)))
    b=u(0)+wgt(w)
   elif v[0]=='integer'and v[1]==0:b=u(1)+u(v[2])+u(v[3])
   else:b=u(2)+tree(json.loads((P/'LPBB'/str(j)).read_text()))
   options.append((len(b),j,b))
  _,j,b=min(options);books.append((j,b))
 raw=u(len(books))+b''.join(u(j)+b for j,b in books);gz=lzma.compress(raw,preset=8);sh=[]
 for j in range(0,len(gz),7200):
  n='proof-%03d.b64'%(j//7200);(out/n).write_text(base64.b64encode(gz[j:j+7200]).decode()+'\n');sh.append(n)
 h=lambda a:hashlib.sha256(a).hexdigest()
 meta=dict(boards=len(rows),orbits=len(books),domain=h(('\n'.join(rows)+'\n').encode()),raw=h(raw),xz=h(gz),shards=sh)
 (out/'manifest.json').write_text(json.dumps(meta,separators=(',',':'))+'\n');print(len(raw),len(gz),len(sh),meta['xz'])
def read(out):
 meta=json.loads((out/'manifest.json').read_text());bb=b''.join(base64.b64decode((out/s).read_text().strip(),validate=True)for s in meta['shards']);assert hashlib.sha256(bb).hexdigest()==meta['xz'];v=lzma.decompress(bb);assert hashlib.sha256(v).hexdigest()==meta['raw'];it=iter(v)
 def get():
  z=0
  for sh in range(0,64,7):
   j=next(it);z|=(j&127)<<sh
   if j<128:return z
  raise AssertionError
 def getw():
  g=[];j=-1
  for _ in range(get()):
   j+=1+get();z=get();assert z>0;g.append([j,(z+1)//2*(-1 if z%2 else 1)])
  return g
 def gett():
  c=get()
  if c==0:return ['p',get(),getw()]
  assert c==1;return ['s',get(),get(),gett(),gett()]
 out={}
 for _ in range(get()):
  j=get();n=get();assert j not in out
  if n==0:out[j]=['p',getw()]
  elif n==1:out[j]=['d',get(),get()]
  else:assert n==2;out[j]=['t',gett()]
 assert next(it,None)is None;return meta,out
if __name__=='__main__':write(Path(sys.argv[1]),Path(sys.argv[2]))
