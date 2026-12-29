"""Literal local edge ledger, exact cap inequalities, complete rank-38 positive mixed sphere."""
from itertools import product,combinations
from collections import Counter
def own(a,b):return int(a*b>0)
def check():
    # Core labels (h,z_i,z_j); a Y-station is owned once for each split.
    core=[(h,i,j) for h,i,j in product((-1,1),repeat=3)]
    priv=[(0,d,0) for d in (-2,2)]+[(0,0,d)for d in (-2,2)]
    tags=core+priv+[(0,0,0)]
    seen=Counter()
    for a in tags:
      for b in tags:
        # No physical edge joins two equal nonzero values on a daughter's shore.
        if any((a[0]+s*a[k])*(b[0]+s*b[k])>0 for k in (1,2) for s in (-1,1)):continue
        nc=sum(own(a[1]+s*a[2],b[1]+s*b[2]) for s in (-1,1))
        sep=all(a[k]==b[k]for k in (1,2))and a[0]*b[0]==-1
        pc=not a[0]and not b[0]and bool(a[1]*b[2] or a[2]*b[1])
        assert nc==int(sep or pc)
        if sep or pc:
            # For a core crossing orient at its positive endpoint, for private pairs use their signs.
            c=1 if own(a[1]+a[2],b[1]+b[2]) else -1
            if sep:assert c==a[1]*a[2]
            else:assert 4*c==a[1]*b[2]+a[2]*b[1]
        seen[nc]+=1
    print('all ordered legal two-split site-type pairs:',sorted(seen.items()))
    # Two complementary partitions with all intersections <=1 fit at most four indices.
    for m in range(10):
      valid=False
      for i in range(m+1):
       for j in range(m+1):
        for k in range(m+1):
         a=(k,i-k,j-k,m-i-j+k)
         valid|=min(a)>=0 and max(a)<=1
      assert valid==(m<=4)
    # Finite 5-space same as prior printed basis, not a real-point existence test.
    def dot(x,y):return (sum(x[i]*y[i] for i in range(5))+2*x[4]*y[4])%7
    V=[(t,*x) for t in (4,5) for x in product(range(7),repeat=4) if dot((t,*x),(t,*x))==1]
    one=[0]*len(V);three=[0]*len(V)
    for i,v in enumerate(V):
      for j in range(i):
        d=dot(v,V[j])
        if d in(4,5):
          one[j]|=1<<i
          if d==5:three[i]|=1<<j
    out=Counter()
    def walk(r,u,chosen,depth,nv):
      out[depth,nv]+=1
      while r:
       b=r&-r;r^=b;i=b.bit_length()-1
       walk(r&one[i],u,chosen|b,depth+1,nv+int(V[i][0]==5)+(three[i]&chosen).bit_count())
    walk((1<<len(V))-1,0,0,1,0)
    cnt=Counter()
    for (d,v),n in out.items():cnt[d]+=n
    print('positive mixed sphere full anchored census',sorted(cnt.items()))
    print('V-pair indices at maximum size',sorted(v for d,v in out if d==6))
    assert [cnt[i]for i in range(1,8)]==[1,700,71050,1340150,4615800,2510760,0]
    assert sorted(v for d,v in out if d==6)==[0,6,7,9,11,12]
    assert sorted(v for d,v in out if d==5)==[0,1,3,4,5,6,7,8,9,10]
    print('PASS')
if __name__=='__main__':check()
