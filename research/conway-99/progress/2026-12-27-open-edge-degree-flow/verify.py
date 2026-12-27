from itertools import combinations
def run():
 V=set(range(9));N={i:{j for j in V-{i} if i//3==j//3 or i%3==j%3} for i in V}
 for i,j in combinations(V,2):assert len(N[i]&N[j])==2-int(j in N[i])
 steps=contexts=full=0;strict=0;mx=0
 for mask in range(1<<9):
  S={v for v in V if mask>>v&1};D={i:len(N[i]&S) for i in S};E=[(i,j)for i,j in combinations(sorted(S),2)if j in N[i]];op={}
  for i,j in combinations(sorted(S),2):
   K=N[i]&N[j]&S
   if j not in N[i]and len(K)==1:op[i,j]=next(iter(K))
  def L(i,j):return sum(c==i and j in pr for pr,c in op.items())
  for i,j in E:assert L(i,j)-L(j,i)==D[i]-D[j];steps+=1
  assert sum((D[i]-D[j])**2 for i,j in E)==sum(2*D[c]-D[i]-D[j]for(i,j),c in op.items())
  assert sum(abs(D[i]-D[j])for i,j in E)<=2*len(op)
  for p in S:
   contexts+=1;U=N[p]&S;R=S-({p}|U);W=V-S;empty=sum(len(N[v]&U)==2 for v in W);end=sum(len(N[v]&U)==1 for v in R)
   assert sum(L(p,i) for i in U)==2*empty and sum(L(i,p) for i in U)==end
   A=B=0
   for i in U:
    K=(N[i]&S)-{p};stock=sum((min(i,r),max(i,r)) in op for r in R)
    z=[len(N[v]&R)-len(K)+1 for v in K];aa=sum(max(0,h)for h in z);bb=max(0,sum(z));A+=aa;B+=bb
    assert stock>=aa>=bb
   strict+=int(A>B);mx=max(mx,A-B)
   assert len(op)>=empty+end+A
   if N[p]<=S:
    full+=1;assert empty==len(W) and end==0
    assert A==sum(max(0,D[v]-D[i])for i in U for v in (N[i]&S)-{p})
 print('PASS 512 subsets; oriented-edge identities (unordered instances)',steps,'rooted restrictions',contexts,'closed-star restrictions',full,'strict pointwise improvements',strict,'largest gain',mx)
if __name__=='__main__':run()
