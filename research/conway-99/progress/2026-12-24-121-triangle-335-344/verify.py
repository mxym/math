from itertools import product
V={3:[(0,0,0),(1,1,0),(2,2,0),(2,3,1),(2,4,2)],4:[(0,1,0),(1,2,0),(2,3,0)],5:[(0,2,0),(1,3,0)]}
def solve(A):
 sol=[]
 for T in product(*(V[a]for a in A)):
  d,e,w=zip(*T)
  for u in range(min(e)+1):
   J=[e[i]-u+sum(w)-w[i]for i in range(3)]
   cost=[36+2*(2*a-sum(A)) for a in A]
   if any(s<=24 and j for s,j in zip(cost,J)):continue
   slack=[]
   for i in range(3):
    b=(i+1)%3;c=(i+2)%3
    need=max(0,2*d[i]-2*w[i]-(e[b]-u)-(e[c]-u))
    slack.append(cost[i]-2*J[i]-5*(6-d[i])-d[b]-d[c]-need)
   if min(slack)>=0:sol.append((T,u,tuple(J),tuple(slack)))
 return sol
for A,n in [((3,3,5),3),((3,4,4),8),((3,4,5),0),((3,5,5),0)]:
 z=solve(A);assert len(z)==n
 good0=0
 for T,u,J,slack in z:
  blocked=False
  for i,a in enumerate(A):
   s=36+2*(2*a-sum(A))
   if s==26 and J[i]:
    d,e,w=T[i];others=[T[j][2]for j in range(3)if j!=i]
    assert d==2 and J[i]==1 and e-u==1 and sum(others)==0
    blocked=True
  good0+=not blocked
 print(A,'admissible necessary rows',len(z),'after isolated-121 obstruction',good0)
print("PASS")
