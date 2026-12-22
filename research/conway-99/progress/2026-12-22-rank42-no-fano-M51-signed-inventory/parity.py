from projection import *
ABSENT.remove((3,35));expected=({(0,26):4,(3,35):8},{(0,26):4,(2,32):4,(3,35):4,(4,44):8})
for s in(0,1):
 for n in(1,2):
  D={at:(1+int(at[0]!=0))*sum(y for x,y in c)for at,c in hist(s,True,(0,0,0,0),n).items()};D={k:x for k,x in D.items()if x};assert D==({}if n==1 else expected[s]);print('ROW',s,n,D)
print('VERIFIED general T232-T335+2T444=0')
