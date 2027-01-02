"""Integer replay. No LP solver or numpy is imported."""
import base64,gzip,json,sys,hashlib
from pathlib import Path
from functools import cache
here=Path(__file__).resolve().parent
prior=(Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/"2027-01-02-ordinary-127-three-exceptions").resolve()
assert hashlib.sha256((prior/'boards.py').read_bytes()).hexdigest()=='c4f4b9cb8ce907c55e962e21176e14237eff315c80d807f34579691bf13fb709'
sys.path.insert(0,str(prior));from boards import *
def signs(s):return tuple((s>>2*i&1)-(s>>(2*i+1)&1)for i in range(8))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def main():
 N=rows(boards()[2]);C0,M=outreach(N);pk=packs(boards()[2])[51]
 c=[(m,s)for m,ss in build(N,pk,M)for s in ss];assert len(c)==len(set(c))==616
 O=[bit(a[j:j+3])for i,X in enumerate(pk)for u,v in X for a in [enc(u,v,i)]for j in (0,3)]
 F=[[int(p>>j&1)-int(q>>j&1)for j in range(18)]for p,q in zip(O[::2],O[1::2])]
 G=[(i,j)for i in range(8)for j in range(4)if i//2!=j];H=[(2*i+a,2*j+b)for i,j in C(range(8),2)for a,b in product(range(2),repeat=2)]
 T=[81]+[10]*18+list(C0.values())+[5]*16+[-4*F[i][j]-sum(F[i][h]for h in bits(N[j]))for i in range(8)for j in range(18)]+[2-dot(F[i],F[2*j])-dot(F[i],F[2*j+1])for i,j in G]
 U=[1-pc(O[x]&O[y])for x,y in H]+[1]
 @cache
 def column(m,s):
  A=[m>>j&1 for j in range(18)];B=[s>>j&1 for j in range(16)];v=signs(s)
  z=([1]+A+[A[i]*A[j]for i,j in C0]+B+[v[i]*a for i in range(8)for a in A]+[v[i]*(v[2*j]+v[2*j+1])for i,j in G])
  u=[B[x]*B[y]for x,y in H]+[int(pc(m)==6)]
  return z,u
 def charge(w,r):return dot(w,r)
 data=json.loads(gzip.decompress(base64.b85decode(''.join(f.read_text().strip()for f in sorted(here.glob('cuts-*.txt'))))))
 removed=set();counts=[];gaps=[]
 for p,a,w in data:
  ma,sa=a;a=tuple(a);assert a in c and a not in removed and ma&p==p and pc(p)==2
  v,u=bits(p);assert N[v]>>u&1
  fa=signs(sa)
  off=([14-pc(ma)]+[2-(ma>>j&1)-pc(N[j]&ma)for j in range(18)]+[-4*fa[i]-sum(F[i][j]for j in bits(ma))for i in range(8)])
  j=len(T);k=j+len(off);lo=w[:j];od=w[j:k];hi=w[k:]
  assert len(hi)==len(U) and all(t<=0 for t in hi)
  def old(m,s):
   eq,ub=column(m,s)
   return dot(lo,eq)+dot(hi,ub)
  rhs=dot(w,T+off+U)-old(*a);assert rhs>0
  count=0
  for m,s in c:
   if (m,s)in removed or m&p==p:continue
   fs=signs(s);share=pc(m&ma)
   z=old(m,s);opp=sum(x*y<0 for x,y in zip(fa,fs))
   same=any(x*y>0 for x,y in zip(fa,fs))
   for b in (0,1):
    if share>2-b or (b and same) or (not b and opp>=3):continue
    if b and any(pc(m&N[j])+int(ma>>j&1)>2-(m>>j&1)for j in range(18)):continue
    cost=z+(dot(od,[1]+[m>>j&1 for j in range(18)]+list(fs))if b else 0)
    assert cost<=0, (len(removed),a,m,s,b,cost)
    count+=1
  counts.append(count);gaps.append(rhs);removed.add(a)
 empty=[(i,j)for i,j in C(range(18),2)if N[i]>>j&1 and not any(a not in removed and a[0]>>i&a[0]>>j&1 for a in c)]
 assert empty
 print('PASS all ranks/all palettes: 4 exceptions impossible:',len(c),len(removed),sum(counts),min(gaps),empty,flush=True)
if __name__=='__main__':main()
