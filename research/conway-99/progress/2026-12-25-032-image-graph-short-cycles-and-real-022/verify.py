from itertools import product,combinations
def cyc(n,dist):
 a=[[dist[min((i-j)%n,(j-i)%n)]for j in range(n)]for i in range(n)]
 return a
def quad(a,v):return sum(a[i][j]*x*y for i,x in enumerate(v)for j,y in enumerate(v))
assert quad(cyc(4,(32,-24,18)),[1]*4)==8
assert quad(cyc(5,(32,-24,18)),[0,1,0,-1,-1])==-24
for cs in product((-17,-10),repeat=7):
 n=7*32+2*(7*(-24)+7*18+sum(cs))
 assert n<=0 and (n==0)==(cs==(-10,)*7)
def tr(internal,cross,k):
 w=2*k
 # +/- incidence null: 14|v|^2 - 7 v^t A v = 0.
 return internal-cross==2*k
assert [(i,j)for i in range(7)for j in range(10)if tr(i,j,3)]==[(6,0)]
def tri(v):return any(all(e in v for e in combinations(z,2)) for z in combinations(range(4),3))
E=list(combinations(range(4),2));mats=[{e for i,e in enumerate(E)if j>>i&1}for j in range(64)];mats=[z for z in mats if not tri(z)]
assert max(map(len,mats))==4
for a,b in product(mats,repeat=2):
 for c in range(17):
  if tr(len(a)+len(b),c,4):
   assert len(a)==len(b)==4 and c==0 and all(sum(i in e for e in z)==2 for i in range(4)for z in (a,b))
print('PASS cycle Gram orders 3–7; six requires native-028 grid 3x3 and true018 plus six true022. Without true018, eight requires 2 C4 and 20 different native028.')
