from itertools import product
# For t>=10 any wing data with summed opposite overlap<=12 must attain t=10, sum m=12.
C=[]
for tau in product(range(4),repeat=4):
 if sum(tau)>6:continue
 for pp in product(*(range(2*x+1)for x in tau)):
  t=sum(pp)
  if t<10:continue
  q=[2+p-x for p,x in zip(pp,tau)]
  if min(q)<0 or q[0]+q[2]>6 or q[1]+q[3]>6:continue
  assert t==10 and sum(tau)==6
  C.append(tau)
C=set(C);assert C
# Budget test without ever assuming a sharp external contact distribution in the original layer.
valid=set();check=0
for tau in C:
 ac=sum(max(0,d-1)for d in tau)
 for e in range(0,49,4):
  for be in range(4):
   four=12-e//4-3*be
   if four<0 or tau.count(2)>four or tau.count(3)>be:continue
   for md in product(range(4),repeat=2):
    u=e-sum(md)
    if not 0<=u<=30:continue
    if e==0 and any(md):continue
    am=sum(max(0,d-1)for d in md)
    for ap in range(21):
     check+=1
     # easier bound permits more profiles than actual; any real graph survives these tests
     L=10+u-e//2;H=12-e//4-be-ac-am-ap
     if L>H:continue
     assert e==0 and be==0 and u==0 and ap==0 and ac==2 and L==H==10
     assert sorted(tau)==[1,1,2,2]
     valid.add((L,tau.count(2)))
assert valid=={(10,2)} and 4>2+1
print('PASS four-corner frames',len(C),'height inequalities',check,'only (I four-hits, corner four-hits)',valid,'four required > three possible')
