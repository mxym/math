from fractions import Fraction
assert 3*10==10*3==30 and 20-10==10 and 2+10==12
assert 12*(12-2)-20*3==60
best=[]
for n in range(67):
 G=min(130,(363+2*n)//3)
 for g in range(G+1):
  assert 3*(924+2*n-6*g)>=594-6*n
  best.append(min(693+3*g,1386-30*n))
assert max(best)==1074 and 1386-30*15==936 and 1386-30*16==906
print("PASS: shared third row has 12 prism neighbours and zero deficit; 60n <= 2772-2P; allrank P <= 1074; at G130, <=936/906.")
