from boards import *
def export():
 arr=[]
 for a,t in [(0,0),(1,0),(1,1)]:
  for board in bank(a,t):
   # first two stations are always the ordered own roots.  Column flag signs arbitrary independently.
   spots=[(j,k,item)for j,path in enumerate(board)for k,item in enumerate(path)]
   ids=sorted(range(14),key=lambda v:((spots[v][2][0]+2)%3 if spots[v][2][0] else 2,v))
   # explicitly put P1, P2 first
   ids=sorted(range(14),key=lambda v:((spots[v][2][0]-1) if spots[v][2][0] else 2,v))
   ns=[sum(1<<i for i,w in enumerate(ids) if spots[w][0]==spots[v][0] and abs(spots[w][1]-spots[v][1])==1)for v in ids]
   fl=[sum(spots[v][2][j+1]<<j for j in range(2))for v in ids]
   assert fl[:2]==[0,0] and all(sum(f>>j&1 for f in fl)==5 for j in range(2))
   arr.append((a,t,ns,fl))
 with open('side.in','w')as f:
  print(len(arr),file=f)
  for a,t,ns,fl in arr:print(a,t,*ns,*fl,file=f)
if __name__=='__main__':export()
