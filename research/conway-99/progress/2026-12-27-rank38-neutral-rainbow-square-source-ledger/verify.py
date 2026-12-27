from itertools import combinations, product
Q=((0,0),(1,0),(0,1),(1,1))
def colors(T,R):
 return {(a+c,b+d) for a,b in T for c,d in R}
for n,num in zip(range(1,5),(4,6,8,9)):
 assert min(len(colors(T,Q)) for T in combinations(Q,n))==num
 assert num-n>=n+1
for d,i in product((14,16),range(16,27,2)):
 for a,b in product(range(-6,7),repeat=2):
  if d*(a*a+b*b)<=4*i-35 and max(abs(a),abs(b))>=2:
   assert sorted((abs(a),abs(b)))==[0,2] and i-d<14
assert [(4*26-5-2*d,4*26-5-d) for d in (14,16)]==[(71,85),(67,83)]
# Exhaust every pattern of deleting at most one exceptional corner edge per outside point.
for t in range(1,5):
 for T in combinations(Q,t):
  for missing in product(range(5),repeat=t):
   out={(a+c,b+d) for i,(a,b) in enumerate(T) for j,(c,d) in enumerate(Q) if j!=missing[i]}
   assert len(out)>=t+1
# Sharp four-block: enumerate every acyclic three-edge choice, count actual distinct sums and heavy edges.
def span(E):
 S={0}
 for _ in range(4):
  for a,b in E:
   if a in S or b in S:S|={a,b}
 return len(S)==4
sol=[]
for E in combinations(combinations(range(4),2),3):
 if not span(E):continue
 C={(Q[a][0]+Q[b][0],Q[a][1]+Q[b][1]) for a,b in E}
 if len(C)!=3:continue
 sol.append(sum(sum((Q[a][j]-Q[b][j])**2 for j in (0,1))==1 for a,b in E))
assert min(sol)==2
print('PASS: exact four fibers, all heavy-corner deletion patterns, all size/difference ranges and costs; four-source square optimum = two heavy edges')