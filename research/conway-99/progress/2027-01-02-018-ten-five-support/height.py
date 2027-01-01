def possible(A,X,sg,T,B,need):
 out=set()
 for spots in singles(A,X,sg):
  if any(pc(q&T)>2 for q in spots):continue
  C=Counter(q for q in spots if pc(q)==2)
  for q in spots:
   if pc(q)>2:
    C.update(s(p)for p in combinations(loc(q),2))
  if any(qty>need[q]for q,qty in C.items()):continue
  for m in range(8):
   ds=Counter(v for i,v in enumerate(B)if (m>>i)&1)
   if any(n>C[x] or x not in spots for x,n in ds.items()):continue
   if any(C[x]+B.count(x)-ds[x]>need[x]for x in B):continue
   out.add(m)
 return out
def test(A,X,T,B,need):
 pp=pc(X&P&T);nn=pc(X&N&T)
 ps=possible(A,X,1,T,B,need);ns=possible(A,X,-1,T,B,need)
 return any(not p&n and pp+pc(p)==nn+pc(n) and pp+pc(p)<=2 and 3-pp+pc(n)<=3 for p,n in product(ps,ns))
