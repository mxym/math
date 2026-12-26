from itertools import combinations
W=["aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]
source=[{(i+j)%7 for j in (0,1,2,4)}for i in range(7)]
assert all(len(x)==4 for x in source) and all(len(a&b)==2 for a,b in combinations(source,2))
squares=[(frozenset((i,j)),frozenset(source[i]&source[j])) for i,j in combinations(range(7),2)]
def touche(p,q):return bool(p[0]&q[0])and bool(p[1]&q[1])
cliques=[sum(all(touche(x,y)for x,y in combinations(v,2)) for v in combinations(squares,k))for k in (1,2,3,4)]
print('square cliques',cliques)
assert cliques==[21,84,84,0]
keep=[]
for w in W:
 E=[(i,j)for i in range(10)for j in range(i)];ne=[set()for _ in range(10)]
 for (i,j),x in zip(E,w):
  assert x in 'ac'
  if x=='c':ne[i].add(j);ne[j].add(i)
 alpha=max(len(q)for ns in ne for k in range(len(ns)+1) for q in combinations(ns,k) if all(i not in ne[j]for i,j in combinations(q,2)))
 print('maximum point-independent heavy neighborhood',alpha)
 keep.append(alpha<=3)
assert keep==[True,False,False]
print('PASS: in the no018/no026/no125 domain ten ordinary Fanos require the unique first balanced host.')
