from itertools import permutations
from pathlib import Path
E=[(0,1),(0,2),(0,3),(0,4),(1,2),(3,4),(1,5),(3,5),(2,6),(4,6),(5,6)]
P=[(1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6)]
G={tuple(sorted(e)) for e in E}
T=[tuple(P.index(tuple(sorted((s[a],s[b])))) for a,b in P) for s in permutations(range(7)) if {tuple(sorted((s[a],s[b]))) for a,b in E}==G]
assert len(T)==4
def left(s,t):return tuple(t[k] for k in s)
def right(s,t):return tuple(s[k] for k in t)
U=list(permutations(range(7)))
A=[s for s in U if s==min(left(s,t) for t in T)]
B=[s for s in A if s==min(right(left(s,t),v) for t in T for v in T)]
assert len(A)==1260 and len(B)==330
if __name__=='__main__':
 for name,ls in [('B',B),('C',A)]:
  Path(name+'perm.txt').write_text(''.join(' '.join(map(str,s))+'\n' for s in ls))
 print('Aut',len(T),'perms',len(B),len(A))
