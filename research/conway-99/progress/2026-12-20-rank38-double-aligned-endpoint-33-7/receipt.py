import sys,json,zlib,base64
from pathlib import Path
p=Path(sys.argv[1]);D=json.load(open(p/'certificate.json'));O=json.load(open(p/'cap-tables.json'));live=None
def extract(opt):
 n,m,s,c,buf=opt
 return n,m,s,c,json.loads(zlib.decompress(base64.b64decode(buf)))
if len(sys.argv)>2:
 live={};k=None
 for l in open(sys.argv[2]):
  a=l.split()
  if not a:continue
  if a[0]=='RAY':k=a[1]
  if a[0]=='AXREPORT':
   assert k not in live
   live[k]=[int(z)for z in a[1:5]]+[a[5]]
 assert {k:extract(v)for k,v in live.items()}=={k:extract(v)for k,v in O.items()}
s0=0;assert set(O)==set(D['expected'])
for k,v in O.items():
 n,m,s,c,rows=extract(v);n1,nz,s1,c1,goal=D['expected'][k]
 assert n==m==n1==len(rows) and(s,c)==(s1,c1)
 for i,(j,word,mul,norm,done,z,g)in enumerate(rows):assert i==j and mul==1 and done==z==nz==sum(g) and g[3:]==[0,0]
 assert [sum(r[6][i]for r in rows)for i in range(5)]==goal
 s0+=n*nz;print(k,s,c,n,nz,goal)
assert s0==106583;print('all cap pairs',s0)
