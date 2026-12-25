from math import comb
from itertools import product
def eligible(G):
 R=[]
 for n in range(67):
  D=924+2*n-6*G
  if D<132 or 8*n>924-6*G:continue # L>=10n
  for w in range(n//3+1):
   for v in range((n-3*w)//2+1):
    u=n-3*w-2*v; L=20*u+30*v+30*w
    if D<L+6*u:continue
    N2=D-L-3*u
    b=max(0,comb(w,2)-w*w//4)if N2<45 else 0
    if 3*D < 594-6*n+4*b:continue
    R.append((n,u,v,w,D,L,N2,b))
 return R
def main():
 assert not any(eligible(G)for G in range(131,232))
 L=eligible(130);assert L==[(15,0,0,5,174,150,24,4),(16,1,0,5,176,170,3,4),(18,0,0,6,180,180,0,6)]
 assert 3*174-(594-6*15+4*4)==2 and 3*174<594-6*15+4*5
 assert (924-198)//6==121
 print('G=131..231: zero feasible inventories. G=130 arithmetic:',L)
 print('18-full case has D=L and a double-full point, impossible. No-full-line bound: 121.')
if __name__=='__main__':main()
