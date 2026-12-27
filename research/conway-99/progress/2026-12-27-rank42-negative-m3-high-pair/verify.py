from itertools import product
def main():
 out=set()
 for u,a,b in product((-1,0,1),repeat=3):
  word=(-1,u,a,b);positive=word.count(1);negative=word.count(-1)
  if positive<1 or u==-1 or (a,b)==(-1,-1):continue # sees z, so cannot be the common neighbor of the unique negative pair
  if (a,b)==(1,1):continue # P stable
  nout=positive+2-negative
  if not 0<=nout<=1:continue # all low F see z and cannot also see C4
  out.add((u,tuple(sorted((a,b))),positive,negative,nout))
 assert out=={(1,(-1,0),1,2,1),(0,(-1,1),1,2,1)}
 print('PASS both m=3 spectra force the high matched C-F edge, positive-or-neutral U4, and exactly two signed X matching shapes.')
if __name__=='__main__':main()
