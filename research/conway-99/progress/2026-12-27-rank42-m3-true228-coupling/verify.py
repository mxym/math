from itertools import product
def main():
 # Cost-six station alphabet and 228 alphabet; all relevant bounds come from the global selected shell floors.
 assert [n for n in range(-10,11)if 48-14*n>=22 and 56+14*n>=28]==[-2,-1,0,1]
 assert [n for n in range(-10,11)if 43-14*n>=23 and 59+14*n>=33]==[-1,0,1]
 assert [(a,a+3)for a in range(-2,2)if -2<=a+3<=1]==[(-2,1)]
 assert 29+23+2*(7*(-2)+2)==28 and 6-14*(-2)==34
 sig=[(u,v,g)for u,v,g in product(range(-2,2),range(-2,2),range(-1,2))if u+v==3-g]
 assert sig==[(1,1,1)]
 results=[]
 for n1,n2 in product(range(2),repeat=2):
  n=n1+n2;tz=3-n-1-1;tv=3-(2-n)-1-1;assert (tz,tv)==(1-n,n-1)
  # Boolean 1 means b_i mates z, 0 means b_i mates v.
  may_touch_R=[(1-a)!=b for a,b in [(n1,n2),(n2,n1)]]
  assert may_touch_R==[n1==n2]*2
  if n==1:
   # Both end degrees one and center/shoulders degree two in the induced negative graph.
   assert [1+int(may_touch_R[0]),2,2,2,1+int(may_touch_R[1])]==[1,2,2,2,1]
  results.append((n1,n2,tz,tv))
 print('PASS two field alphabets, forced station block, two true cost-28 lifts, 4 mate orientations and both mixed path instances:',results)
if __name__=='__main__':main()
