from itertools import combinations,product
M16=[(53,77,83,106,154,166,169,212),(85,90,102,105,141,147,170,180),(58,86,89,101,149,163,172,202),(86,89,101,106,149,154,163,172),(85,90,102,105,150,153,165,170)]
ALL=(1<<16)-1
def bit(i):return 1<<i
def bits(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
def clq(G):
 # 0-index bit graph; certified upper by exhaustion using proper greedy-coloring on each live subgraph
 best=[];nodes=0
 def search(R,P):
  nonlocal best,nodes
  nodes+=1
  if len(R)>len(best):best=R
  idx=[];bs=[];k=0;left=P
  while left:
   k+=1;A=left
   while A:
    x=A&-A;v=x.bit_length()-1;A-=x;left-=x;idx.append(v);bs.append(k);A&=~G[v]
  for v,k in zip(idx[::-1],bs[::-1]):
   if len(R)+k<=len(best):return
   search(R+[v],P&G[v]);P &=~bit(v)
 search([],bit(len(G))-1)
 return len(best),nodes
def study(cols):
 g=[sum(bit(j+8)for j,v in enumerate(cols)if v>>i&1)for i in range(8)]+list(cols)
 assert all(x.bit_count()==4 for x in g)
 sq=[]
 for x,y in combinations(range(8),2):
  com=g[x]&g[y]
  assert com.bit_count()<=2
  if com.bit_count()==2:sq.append(bit(x)|bit(y)|com)
 cand=[]
 for s in sq:
  n=s
  for i in bits(s):n|=g[i]
  for x in bits(255&~n):
   for y in bits(g[x]&~n):
    e=bit(x)|bit(y)
    cand.append((s,e,(s&255)|(e&65280),(s&65280)|(e&255)))
 def allowed(a,b):
  p,n=a[2:];q,r=b[2:]
  for u,v,z in ((p,q,n&r),(p,r,n&q),(n,q,p&r),(n,r,p&q)):
   w=u&v
   if w.bit_count()>2:return False
   if w.bit_count()==2:
    i,j=bits(w)
    if (g[i]&g[j])&~z:return False
  if all((u&v).bit_count()<=1 for u in (p,n)for v in (q,r)):return True
  for qq,rr in ((q,r),(r,q)):
   A=p&qq;B=n&rr;C=p&rr;D=n&qq
   if max(C.bit_count(),D.bit_count())<=1 and all(g[i]&B==B for i in bits(A)):return True
  return False
 G=[0]*len(cand);red=[0]*len(cand)
 def potential_red(a,b):
  p,n=a[2:];q,r=b[2:]
  for qq,rr in [(q,r),(r,q)]:
   A=p&qq;B=n&rr;C=p&rr;D=n&qq
   if max(A.bit_count(),B.bit_count())>2 or max(C.bit_count(),D.bit_count())>1:continue
   if all(g[i]&B==B for i in bits(A)) and all(g[i]&D==D for i in bits(C)):return True
  return False
 for i,j in combinations(range(len(cand)),2):
  if not allowed(cand[i],cand[j]):continue
  G[i]|=bit(j);G[j]|=bit(i)
  if potential_red(cand[i],cand[j]):red[i]|=bit(j);red[j]|=bit(i)
 return len(sq),len(cand),sum(x.bit_count()for x in G)//2,clq(G),sum(x.bit_count()for x in red)//2,clq(red)
if __name__=='__main__':
 for c in M16:print(study(c),flush=True)
