from itertools import permutations,combinations as cb,product
def reps():
 r=[43,86,89,101,149,172,178,202]
 matching=cyc=0
 coll=set()
 for p in permutations(range(8)):
  if not all((r[p[i]]>>i)&1 for i in range(8)):continue
  matching+=1
  safe=lambda i,j: not any(k not in(i,j) and ((r[p[k]]>>i)&(r[p[k]]>>j)&1 or (r[p[i]]>>k)&(r[p[j]]>>k)&1) for k in range(8))
  su=[[j for j in range(8) if j!=i and safe(i,j)] for i in range(8)]
  def walk(x):
   nonlocal cyc
   if len(x)==8:
    if x[0] not in su[x[-1]] or x[1]>x[-1]:return
    cyc+=1
    def code(z,flip):
     return tuple(sum((((r[p[i]]>>j)&1) if not flip else ((r[p[j]]>>i)&1))<<b for b,j in enumerate(z)) for i in z)
    coll.add(min(code(tuple(x[(a+o*b)%8]for b in range(8)),fl)for a in range(8) for o in(-1,1) for fl in(0,1)));return
   for k in su[x[-1]]:
    if k not in x:walk(x+(k,))
  walk((0,))
 assert (matching,cyc)==(258,85)
 return sorted(coll)

def action(r,a,o,transpose):
 perm=[(a+o*j)%8 for j in range(8)]
 return tuple(sum(((r[j]>>i&1)if transpose else (r[i]>>j&1))<<b for b,j in enumerate(perm))for i in perm)
def boards():
 R=reps()
 A=sorted({action(r,a,o,t) for r in R for a in range(8)for o in(-1,1)for t in(0,1)})
 V=range(1,8)
 D={tuple(sorted(sum((u&v).bit_count()%2<<i for i,v in enumerate(p))for u in V))for p in permutations(V)}
 B=sorted(p for rows in D for p in permutations(rows)if all(v>>i&1 for i,v in enumerate(p)))
 assert (len(R),len(A),len(B))==(15,170,4320)
 return R,A,B
