# Exact finite signed register check complementing the physical definitions in README.
for eta in (-1,1):
 for k in (0,1):
  v=7*eta; rs=7*eta*k-v
  assert rs in (-7,0,7)
  assert (rs==0)==(k==1)
  if not k: assert rs==-7*eta
for x in (2,-2,4,-4):
 for q in (1,-1,4,-4): assert (q*x)%7
assert 7*(-1)-(-7)==0 and 7*(0)-0==0
for a in range(4):
 for c in range(4):
  for b in range(4):
   for b0 in range(b+1):
    for h in range(2*b0,2*b+2*a+1):
     isolated=a+c+h-2*b0
     assert isolated+2*(b+b0)==a+c+h+2*b
print('PASS: active/inactive signed reflection phases, disjoint-component ledger')
