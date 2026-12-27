from itertools import product
def main():
 rows=[]
 for b in range(3):
  n2=6-b;n1=44-2*n2;n0=59-n1-n2
  assert(n0,n1,n2)==(21-b,32+2*b,6-b)
  z=n0+4; forced=n0+4-2*b
  gaps=[]
  for g in range(17):
   differences=28-forced+min(2*b,g)
   overlap=63-z-differences
   total=32-g
   gaps.append(overlap-total)
   assert overlap-total==3-2*b+g-min(2*b,g)
  rows.append((b,z,forced,min(gaps)))
 assert rows==[(0,25,25,3),(1,24,22,1),(2,23,19,-1)]
 assert all(n>0 for b,z,w,n in rows if b<=1)
 print("PASS: (double pairs,zero-sites,forced witnesses,min contradiction) =",rows[:2])
 print("The general count requires at least two doubled remote pairs; the four-arm theorem permits at most one.")
if __name__=='__main__': main()
