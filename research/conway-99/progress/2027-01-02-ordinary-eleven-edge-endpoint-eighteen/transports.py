from pathlib import Path
from hashlib import sha256
W=Path(__file__).resolve().parent
def rows(raw,cert):
 a=[]
 for row in raw.splitlines():
  *v,g=row.split(); v=list(map(int,v)); assert len(v)==11 and all(x.bit_count()==3 for x in v) and len(g)==55
  G=[[16*(i==j)for i in range(11)]for j in range(11)];t=0
  for i in range(11):
   for j in range(i): G[i][j]=G[j][i]=g[t]-48;t+=1
  a.append((v,G))
 assert len(a)==34853 and sha256(raw).hexdigest()=='ae8f94217a21c66ae1bd5834f37b9e4b511a5f0517a0cf2273651d5a8c3e5d2b'
 rep=[]
 for d,(rec,row) in enumerate(zip(a,cert.splitlines(),strict=True)):
  i,j,s=row.split();i,j=int(i),int(j);assert i==d and 0<=j<=i; pi=[v-65 for v in s]; f=pi[:11];t=[z-11 for z in pi[11:]]
  assert sorted(f)==list(range(11)) and sorted(t)==list(range(12))
  A,G=rec;B,H=a[j]
  assert all(sum(1<<t[l]for l in range(12)if A[k]>>l&1)==B[f[k]]for k in range(11))
  assert all(G[k][l]==H[f[k]][f[l]]for k in range(11)for l in range(k))
  rep.append(j);assert rep[rep[-1]]==rep[-1]
 assert len(rep)==34853 and len(set(rep))==19923;return rep
if __name__=='__main__':
 raw=(W/'whole11.txt').read_bytes();c=(W/'representations11.txt').read_bytes();r=rows(raw,c);print('front',len(r),'distinct representatives',len(set(r)),'transport proof',sha256(c).hexdigest())
