"""Validate all first/second-cap counts; a supplied complete live transcript must agree row for row."""
import json,sys,base64,zlib
def expand(b):return json.loads(zlib.decompress(base64.b64decode(b)))
D=json.load(open(sys.argv[1])); tab=D['cap_tables']
L={}
if len(sys.argv)>2:
 ray=None
 for line in open(sys.argv[2]):
  v=line.split()
  if not v:continue
  if v[0]=='RAY':ray=v[1];assert ray in tab and ray not in L
  if v[0]=='AXREPORT':
   assert ray is not None and len(v)==6
   L[ray]=list(map(int,v[1:5]))+[v[5]];ray=None
 assert set(L)==set(tab)
assert set(tab)=={str(f['id']) for f in D['fibers'] if f['proof'][0]=='STAR'}
total=0
for k,v in tab.items():
 n,m,s,c,b=v;R=expand(b);assert n==m==len(R)>0
 if L:assert L[k][:4]==v[:4] and expand(L[k][4])==R
 z=R[0][5];assert z>0
 for j,(i,x,mult,norm,done,sz,G) in enumerate(R):
  assert i==j and mult==1 and 0<=norm<7 and done==sz==z==sum(G) and min(G)>=0 and len(G)==5 and G[3:]==[0,0]
 assert len({r[1] for r in R})==n
 total+=n*z;print(k,s,c,n,z,n*z)
print('physical ordered cap pairs:',total)
assert total==D['total']
