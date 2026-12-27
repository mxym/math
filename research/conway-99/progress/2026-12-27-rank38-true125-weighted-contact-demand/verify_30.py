from itertools import combinations,combinations_with_replacement,product, permutations
from collections import Counter
def base(n):
 return [(-1 if i==j else 0)+3 for i in range(n)for j in range(n)]
def rankF(n,z,lim=6):
 B=[z[i*n:i*n+n]for i in range(n)];i=0
 for j in range(n):
  p=next((v for v in range(i,n) if B[v][j]%7),None)
  if p is None:continue
  B[i],B[p]=B[p],B[i]; k=pow(B[i][j],-1,7)
  for t in range(i+1,n):
   v=B[t][j]*k%7
   if v:
    for c in range(j+1,n):B[t][c]=(B[t][c]-v*B[i][c])%7
  i+=1
  if i>lim:return i
 return i
def grams(n,es,ws,net):
 ed=list(combinations(range(n),2));A=base(n);p=[e for e in ed if e not in es]
 for (i,j),w in zip(es,ws):A[i*n+j]+=w;A[j*n+i]+=w
 total=kept=0
 for h in range(sum(ws)-net+1):
  for ps in combinations_with_replacement(p,h):
   B=A[:]
   for i,j in ps:B[i*n+j]-=1;B[j*n+i]-=1
   rk=rankF(n,B)
   total+=1
   kept+=int(rk<=6)
 return total,kept

def run():
    # wr in this file is (40-d)/2: heavy shorts positive, longer distances negative.
    results={}
    def check(group,n,es,ws,J):
        total,kept=grams(n,es,ws,J);assert not kept,(n,es,ws,J,kept)
        results[group]=results.get(group,0)+total
    for w in range(1,6):
        # no excess or one unit on a different edge
        check('n8 one short, excess <=1',8,[(0,1)],(w,),w-1)
    for w in range(3,6):check('n9 one short',9,[(0,1)],(w,),3)
    for es in [[(0,1),(1,2)],[(0,1),(2,3)]]:
        for ws in combinations_with_replacement(range(1,6),2):
            if sum(ws)>=9:check('n9 two short, deficit >=9',9,es,ws,9)
    shapes=[[(0,1),(1,2),(0,2)],[(0,1),(0,2),(0,3)],[(0,1),(1,2),(2,3)],
        [(0,1),(1,2),(3,4)],[(0,1),(2,3),(4,5)]]
    for es in shapes:
        for ws in product(range(1,6),repeat=3):
            if sum(ws)>=13:check('n10 three short',10,es,ws,13)
    for ws in combinations_with_replacement(range(1,6),5):
        if sum(ws)>=22:check('n11 five-edge matching',11,[(0,1),(2,3),(4,5),(6,7),(8,9)],ws,22)
    for n,a,b,c,J,q,P,M,R2 in [
        (8,2,1,1,-4,-3,1,0,33),(9,3,1,1,3,-4,-1,1,48),
        (10,3,1,1,13,-3,0,0,33),(11,3,1,1,22,-2,1,-1,26),
        (12,4,1,1,34,-3,-1,0,37),(13,3,2,1,49,2,1,0,26),
        (14,3,2,1,66,3,2,-1,45)]:
        assert n-2*a+2*b-9*c==q
        assert (n-3*a-2*b+c,-n+2*a+3*b+c)==(P,M)
        off=50*(a*a+b*b)+99*c*c+40*a*b+44*a*c-44*b*c-2*n*(18*a+10*b+11*c)
        assert 5*n*n+20*n+2*J+off==R2
        z=-11*q; sgn=1 if z>0 else -1
        assert R2==abs(z)+2*P*(P-sgn)+2*M*(M-sgn)
    assert (14*13)//13==2*(14-7)
    for k,t in results.items():print(k,t,'tested, zero ranks <=6')
    print('PASS weighted distance-30 global debit')
if __name__=='__main__':run()
