def cost(a,b,k,e):
 return 21*(a+b)+2*(a-b)**2+14*e-14*k*(a+b)+28*k*k
def odd(n):return 2-(6*n-n*n+1)//2
assert [odd(n) for n in range(1,14,2)]==[-1,-3,-1,5,15,29,47]
for n in range(1,14,2):
 for e in range(196):
  assert cost(n,n,n//2,e)==cost(n,n,n//2+1,e)==14*(2-odd(n)+e)
rows=[(6,6,(3,),0),(7,6,(3,),-19),(8,6,(3,4),-34),(7,7,(3,4),-42),(8,7,(4,),-75),(8,8,(4,),-112)]
for a,b,ks,h in rows:
 for k in ks:
  for e in range(a*b+1):assert cost(a,b,k,e)==h+14*e
assert cost(7,6,3,2)<21 and cost(7,6,3,3)==23
assert cost(8,7,4,6)<21 and cost(8,7,4,7)==23
assert cost(8,6,3,4)==22 and cost(8,6,3,3)<22
assert 4*8-7==1+6*4<1+5+5*4
assert 7*13-28*3==7 and 7*15-28*4==-7
print('PASS: all odd cuts; six isolate prices; entire (7,7) E4 excluded; native (8,7) E7 never a station.')
