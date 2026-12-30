from itertools import combinations
C=range(8);I={2,3};V={4,5};W={6,7};r,s=0,1
f=[(j in I|{r})-(j in V|{s})for j in C]
g=[(j in I|{s})-(j in W|{r})for j in C]
h=[3*((j==r)-(j==s))-a+b for j,a,b in zip(C,f,g)]
assert h==[(j in V|{r})-(j in W|{s})for j in C]
Q=[[3*(j in k)+m*a+n*b for j,a,b in zip(C,u,v)]for k,u,v,m,n in [(I,f,g,-1,-1),(V,f,h,1,-1),(W,g,h,1,1)]]
assert all(z==[int(j in I|V|W)for j in C] for z in Q)
assert 42+32-56==18 and 23+32-28==27 and 50+32-56==26
assert 42*3+9*18-6*42==36 and 34*2-36==2*16
assert 54+2*(2-2+2)==58 # signs in f+g+h, not the marked station difference
assert 3*18+2*(-2-2-2)==42
# for both corrected exterior labels a,b, lower 14 of the distance
assert 42+2*7*(-2-2)==-14
for t in (2,3):
 for caps in (1,2):
  if 8-caps>9-t:continue
  assert 9-t-(8-caps)==caps-t+1
print('PASS: signed traces, three common-shore receipts, correction norms and cap budgets')
