pairs=[];n=0
for a in range(41):
 for b in range(41-a):
  c=40-a-b; n+=1;w=a+2*b+4*c
  if w>84:continue
  P=a*a+b*b+c*c-a*b-b*c-a*c
  d=P-49-7*(81-w);assert d>=0
  if not d:pairs.append((a,b,c))
assert n==861 and pairs==[(16,14,10),(17,14,9)]
assert 65*42+19*30+5*4==3320<41*81
print("PASS",n,pairs)
