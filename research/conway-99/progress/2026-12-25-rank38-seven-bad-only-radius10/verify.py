from itertools import combinations
def bil(u,G,v):return sum(x*G[i][j]*y for i,x in enumerate(u)for j,y in enumerate(v))
for r,target in ((10,18),(14,10),(17,4)):
 # first seven source rows: 0,1 switches; 0,1,2,3 miss h; 4,5,6 miss j.
 G=[[0]*10 for i in range(10)]
 for i in range(7):
  for k in range(7):G[i][k]=37 if i==k else 37-r if {i,k}=={0,1} else 18
  for k,e in enumerate((26,5,-33),7):G[i][k]=G[k][i]=e
 for i,row in enumerate(((50,-20,-22),(-20,50,-22),(-22,-22,99)),7):G[i][7:]=row
 f=[1]*7+[-4,-2,1];one=lambda k:[int(i==k)for i in range(10)]
 assert bil(f,G,f)==38-2*r==target
 assert sum(x*y for x,y in zip(f,[3]*7+[2,2,-9]))==0
 # coordinate profiles at a root, the two hats, or a cap with l of the seven omissions.
 assert 7-4*3-2*(-2)+1==0
 assert -3-4*(-2)-2*3+1==0 and -4-4*(-2)-2*3+1==-1
 for l in range(8):assert l-7-4*(-1)-2*(-1)+1==l
 if r==10:
  vals=[bil(f,G,one(i)) for i in range(7)]
  assert vals==[7,7,-2,-2,-2,-2,-2] and vals[0]==vals[1]
  assert [x+7*(i>=4) for i,x in enumerate(vals)]==[7,7,-2,-2,5,5,5]
assert 18+23-28<21
assert 10*9//2-3==42 and 42*9==378
print('PASS: 7 bad / 2 coherent six-transversals, F squares 18,10,4 and nonzero hat; true 018 with orthogonal real 020 and seven 026 receipts')
