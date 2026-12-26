from itertools import product
def main():
 gs=(0,1,2,3,4,6);base={0:0,1:0,2:0,3:18,4:24,6:0}
 for g in gs:
  for t in range(2*g,13):
   u=t-2*g;price=3*g*u+(36-3*t)*max(0,g-2)
   assert price==base[g]+(0 if g==0 else 3 if g==1 else 6)*u
   assert price>=12*(g-2)-48*(g==6)
 for G in range(110,122):
  a,b=divmod(9*G,99);maxgap=198*G-2*((99-b)*a*a+b*(a+1)**2)
  maxn=max(6,(924-6*G)//30)
  minbill=12*(6*G-462-4*maxn)
  assert minbill>maxgap
  print(G,maxgap,maxn,minbill)
 assert (36-3*8)*(4-2)==24
 print('PASS global G<=109')
if __name__=='__main__':main()