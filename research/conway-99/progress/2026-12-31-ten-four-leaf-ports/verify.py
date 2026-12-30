import collections,itertools,json,pathlib
from parents4 import parents
here=pathlib.Path(__file__).resolve().parent
qs=(1,1,1,1,2,2,2,2)
def board(r):
 c=r[:20:2];neg=r[1:20:2];R=collections.Counter()
 def add(a,b=1):
  if b:R[tuple(a)]+=b
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)])
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4)
 def role(i,m):return [-int(i==j)for j in range(4)]+[-(m>>j&1)for j in range(4)]
 for i,m in zip(c,neg):add(role(i,m))
 for i in range(4):
  for g in range(5):add(role(i,15^(1<<((2+i)%4))if g==0 else 1<<(g-1)),r[20+5*i+g])
 for m,n in zip((3,5,9,6,10,12),r[40:46]):add(role(-1,m),n)
 add(role(-1,0),51-sum(i<0 for i in c)-sum(r[40:46]))
 S=list(R);N=list(R.values());assert sum(N)==99 and min(N)>0
 G=[[sum(n*s[i]*s[j]for s,n in zip(S,N))for j in range(8)]for i in range(8)]
 for i in range(8):assert G[i][i]==(23 if i<4 else 26)
 return S,N,G
def tables(B):
 bits=range(4);big=[m for m in range(16)if m.bit_count()>2];pairs=[m for m in range(16)if m.bit_count()==2]
 cap={m:2-int(sum(i for i in bits if m>>i&1)%2==1)for m in pairs}
 for z in itertools.product(range(2),repeat=5):
  n=dict(zip(big,z))
  for m in pairs:n[m]=cap[m]-sum(v for h,v in zip(big,z)if h&m==m)
  for i in bits:n[1<<i]=10-sum(v for h,v in n.items()if h>>i&1 and h.bit_count()>1)
  n[0]=B-sum(n.values())
  if min(n.values())<0:continue
  assert all(sum(n[m]for m in n if m>>i&1)==10 for i in bits)
  assert all(sum(n[m]for m in n if m&p==p)==cap[p]for p in pairs)
  if n[15]:assert n[15]==1 and n[5]==n[10]==1 and sum(n[1<<i]for i in bits)==32 and n[0]==B-35
  yield n
def main():
 d=json.loads((here/'receipts.json').read_text());raw=list(parents());assert len(raw)==3605
 entry=d['entry'];bank={int(j):v for j,v in d['tickets'].items()};assert len(entry)==len(set(entry))==45 and set(bank)<=set(entry)and len(bank)==27
 keep=set(entry)-set(bank);hist=collections.Counter()
 for j in entry:
  S,N,G=board(raw[j])
  if j in bank:
   r,b,v,a,c=bank[j];s=S[r];assert N[r]>=2 and s[4+b]==-1 and s[(b+1)%4]==s[(b+3)%4]==0
   q=sum(x*y for x,y in zip(qs,v));g=sum(x*y*G[u][w]for u,x in enumerate(v)for w,y in enumerate(v));f=sum(x*y for x,y in zip(v,s))
   nn=g+46+4*a*c+2*(a+c)*(7*f+2*q)
   assert a in(-1,1)and c in(-1,1)and abs(q+a+c)==2 and nn==30
   continue
  # All eight wing terminals physically distinct: wing/mother labels differ.
  labels=[((i+2)%4,(i+1)%4)for i in range(4)]+[((i+3)%4,i)for i in range(4)];assert len(set(labels))==8
  for wing,b in labels:
   r=tuple([-int(k==wing)for k in range(4)]+[-int(k==b)for k in range(4)])
   assert N[S.index(r)]>=1
  B=N[S.index((0,)*8)];hist[B]+=1;t=list(tables(B))
  assert len(t)==8 and sum(n[15]==0 for n in t)==7 and B<41
 assert hist=={39:8,40:10}
 print('PASS 45 -> 27 actual raw-230 contradictions + 18 retained;',dict(hist),'8 remote mask tables each, 7 after four-hit removal; finalized',len(keep)*7)
 print('indices',sorted(keep))
if __name__=='__main__':main()
