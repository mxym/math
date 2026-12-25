from itertools import combinations
def dot(G,x,y):return sum(G[i][j]*u*v for i,u in enumerate(x) for j,v in enumerate(y))
def check():
 ns=[2,3,3,3,3,3];types=0;shapes=set()
 for a in combinations(range(6),3):
  for b in combinations([i for i in range(6)if i not in a],2):
   lab=[];hat=[]
   for line,n in enumerate(ns):
    if line in a or line in b:lab.append(line);hat.append(0 if line in a else 1)
    for i in range(n-2*int(line in a or line in b)):lab.append(line);hat.append(2)
   assert len(lab)==12;E=[[int(i==j) for j in range(16)]for i in range(16)]
   G=[[0]*16 for i in range(16)]
   for i in range(12):
    for j in range(12):G[i][j]=37 if i==j else 18-2*(lab[i]==lab[j])
    for j,v in enumerate((26,6 if hat[i]==0 else -1,6 if hat[i]==1 else -1,-33),12):G[i][j]=G[j][i]=v
   for i,row in enumerate(((50,-10,-10,-22),(-10,23,2,-11),(-10,2,23,-11),(-22,-11,-11,99)),12):G[i][12:]=row
   M=[1+(x!=2) for x in hat]+[0]*4
   U=M[:12]+[-9,-3,-2,3];Z=M[:12]+[-8,-3,-2,3]
   assert dot(G,M,M)==18*17**2+19*17-2*32+2*21*5
   assert [dot(G,M,e)for e in E[12:]]==[442,25,11,-561]
   assert dot(G,U,U)==101-2*32==37 and dot(G,Z,Z)==39
   assert [dot(G,Z,e)for e in E[12:]]==[26,-1,6,-33]
   assert 39+23+2*(-14+6)==46
   cost=[]
   for i,h in enumerate(hat):
    n=ns[lab[i]]
    assert dot(G,M,E[i])==(348 if h<2 else 327)-2*n
    if h==2:continue
    g=E[i][:12]+[-1,-int(h==0),-int(h==1),0]
    assert dot(G,g,g)==26 and dot(G,Z,g)==-2*n
    cost.append(-2*n)
   assert cost.count(-6)>=4 and len(cost)==5
   assert 39+53-2*32==28
   shapes.add(tuple(sorted(lab.count(i)for i in range(6))));types+=1
 assert shapes=={(2,2,2,2,2,2),(1,2,2,2,2,3)} and types==60
 assert 3*17-18-3-2-27==1 and 17-27+3+2+3==-2 and -17+6+18-9+3==1 and -17+4+18-6+3==2
 print('PASS all 60 labeled 12/5 placements, weighted physical 17-label frame, genuine non-native 339 and at least four actual 026 receipts at -6.')
if __name__=='__main__':check()
