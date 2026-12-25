from weighted import generate,possible
from math import comb
def beta(t,k):
 q,r=divmod(t,k)
 return k*comb(q,2)+r*q
def main():
 m=13
 bound=[beta(m*c,4+c)+beta(m*(13-c),42-c)for c in range(5)]
 assert bound==[256,233,233,246,267]
 assert 3*comb(13,2)+6-min(bound)==7
 C=sorted(set(generate()),key=lambda x:(x[:4],str(x[4])))
 assert len(C)==508
 for f in range(3):
  for p in range(8):
   assert all(t>8 for t in possible(C,13,f,p))
 print('PASS: 13 physical partners impossible; 508 exact weighted component signatures, all 24 price profiles above the dimension-six Cayley--Menger ceiling.')
if __name__=='__main__':main()
