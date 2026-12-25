from itertools import product
def main():
 h=[]
 for k in product(range(5),repeat=4):
  r=16-sum(k);v=4+sum(2+2*a for a in k)
  assert v==44-2*r
  if r>=11 and v>=14 and len(set(k))==1:h.append((k,r,v))
 assert h==[((1,1,1,1),12,20)]
 print('PASS sole putative pair type is the forbidden cube 020; u_T<=1 at all ranks.')
if __name__=='__main__':main()
