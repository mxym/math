from itertools import product,combinations,permutations
from math import comb
# Formal Gram on d_z,d_p,d_q,d_t,b,c with stars induced and actual root values.
def matstar(k):return [[23 if i==j else -5 if i*j==0 else 2 for j in range(k)] for i in range(k)]
def calc(coords,h,G):
 return sum(c*v*G[i][j]for i,c in enumerate(coords)for j,v in enumerate(h))
SS=[*range(7,27)]
n=0
for k in (0,1,2):
 eta,theta=int(k>=1),int(k>=2)
 bval=(0,1,1,-theta);cval=(0,1,-eta,1)
 for s in SS:
  G=matstar(4)
  for i in range(4):G[i]+=[7*bval[i]+4,7*cval[i]+4]
  G.append([r[4]for r in G]+[26,26-s])
  G.append([r[5]for r in G[:4]]+[26-s,26])
  fw=[[0,0,0,0,1,-1],[1,1,1,1,-1,-1]]
  f,z=fw
  if k==0:u,v=f,z
  if k==1:u,v=[0,0,1,0,-1,1],[-1,-1,0,-1,1,1]
  if k==2:u,v=[0,0,-1,1,1,-1],[-1,-1,0,0,1,1]
  a=[calc(u,u,G),calc(v,v,G),calc(u,v,G)]
  assert a==[[2*s,58-2*s,0],[2*s-5,67-2*s,2],[2*s-14,80-2*s,0]][k]
  assert tuple(sum(r[:4])+2*sum(r[4:])for r in (u,v))==[(0,0),(1,1),(0,2)][k]
  # values at z and the three leaves; all possible inverses distinguished by charge and relative signs.
  cols=[[3 if i==j else -1 if i*j==0 else 0 for j in range(4)]for i in range(4)]+[bval,cval]
  def at(r):return tuple(sum(c*cols[i][j]for i,c in enumerate(r))for j in range(4))
  assert (at(u),at(v))==[((0,0,1,-1),(0,0,1,1)),((-1,0,1,1),(-1,0,1,-1)),((0,0,-1,1),(-2,0,1,1))][k]
  n+=1
 assert max([x for x in SS if k!=2 or (80-2*x)+3>=35])==(24 if k==2 else 26)
# Triple demands, also each used bad-right mark is counted only with the 2 other slots.
for T in product('gbo',repeat=3):
 a=T.count('g');b=T.count('b');E=[comb(a,2),a*b,comb(b,2)]
 assert E[0]>=a-1 and E[2]>=b-1 and sum(E)>=2*(a+b)-3
assert (comb(7,3)*8*99,99*84)==(27720,8316)
assert (6*7944-27720,4*7944-27720,20*7944-83160)==(19944,4056,75720)
cy=0
for n0 in range(4,13):
 for T in product((0,1),repeat=n0):
  for r in range(1,5):
   ok=sum(all(T[(i+j)%n0] for j in range(r))for i in range(n0))
   assert ok>=r*sum(T)-(r-1)*n0
  cy+=1
# Only possible source four-cycles on the six cap hats of four distinct near labels.
cycles={frozenset(tuple(sorted((x[i-1],x[i])))for i in range(4))for x in permutations(range(4))}
assert len(cycles)==3 and all(len(a&b)==2 for a,b in combinations(cycles,2))
for s in SS:
 G=matstar(5)
 for i in range(5):G[i]+=[4+7*(i in (1,2)),4+7*(i in (3,4))]
 G.append([r[5]for r in G]+[26,26-s])
 G.append([r[6]for r in G[:5]]+[26-s,26])
 w=[1]*5+[-1,-1];d=[0]*5+[1,-1]
 assert (calc(w,w,G),calc(w,d,G))==(67-2*s,0)
for np,nn in [(5,16),(6,17)]:
 for e in range(comb(np,2)+1):
  if 2*(6*np+2*e)-3*nn<=2*comb(np,2)-e:assert e<=1
print('PASS',n,'charged star products; 27 triple occupancies;',cy,'cyclic occupancy words; 3 four-cycles; 20 composite squares; actual demand thresholds 19944/4056/75720')
