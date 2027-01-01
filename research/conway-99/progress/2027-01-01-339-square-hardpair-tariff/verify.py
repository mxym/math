from itertools import combinations,permutations
from collections import Counter
pairs=list(map(frozenset,combinations(range(7),2)))
def bit(i,j):return 1<<pairs.index(frozenset((i,j)))
def wed(xs):return sum(bit(i,j)for i,j in combinations(xs,2))
def description(q):
 a,b,c,d,e,f,g=q
 neg=wed((a,g))|wed((b,e))|wed((c,e,f))|wed((d,f,g));h=bit(a,c)|bit(b,d);s=bit(c,d)
 assert neg.bit_count()==8 and not (neg&h or neg&s or h&s)
 B=frozenset((a,c));C=frozenset((b,d))
 return (neg,h,s),(frozenset((B,C)),frozenset((c,d)),frozenset((e,g)))
R={};first,firstdata=description(tuple(range(7)))
for q in permutations(range(7)):
 k,v=description(q);assert R.setdefault(k,v)==v
assert len(R)==2520
types=sorted(R)
def trial(path,cnt):
 m=len(path);rows=[R[k]for k in path]
 edges=[x[0]for x in rows];H=frozenset.union(*edges);soft={x[1]for x in rows}
 for e in (0,1):
  if e and len({x[2]for x in rows})!=1:continue
  cnt[m,e,0]+=1
  if 2*len(H)+len(soft-H)>15-3*e-2*m:continue
  cnt[m,e,1]+=1
  if len(set(edges))!=m:continue
  cnt[m,e,2]+=1
  exact={};valid=True
  for edge,s,_ in rows:
   Y=frozenset.union(*edge)
   for uv in map(frozenset,combinations(Y,2)):
    z=2 if uv in edge else int(uv==s)
    if exact.setdefault(uv,z)!=z:valid=False
  if not valid:continue
  cnt[m,e,3]+=1
  if any(len(A&frozenset.union(*edge))+sum(frozenset((A,b))in edges for b in edge)>1
         for edge in edges for A in H-edge):continue
  cnt[m,e,4]+=1
def calc():
 cnt=Counter()
 def rec(path,start,used,dual,hard,soft):
  if len(path)>=2:trial(path,cnt)
  if len(path)==3:return
  for i in range(start,len(types)):
   n,h,s=types[i]
   if n&(dual|hard) or h&used or s&dual or n&used&(soft|s):continue
   rec(path+[types[i]],i,used|n,dual|(n&used),hard|h,soft|s)
 n,h,s=first;rec([first],0,n,0,h,s)
 out={(m,e):[cnt[m,e,i]for i in range(5)]for m in (2,3)for e in (0,1)}
 assert out=={(2,0):[412,412,388,86,50],(2,1):[48,24,16,8,0],
              (3,0):[532,164,25,4,0],(3,1):[6,0,0,0,0]}
 for k,v in out.items():print('marks,positive edges',k,'counts',v)
if __name__=='__main__':calc()
