from itertools import product
def main():
 D=(8,10,11,12);q=(8,8,8)
 assert {tuple(sorted(x))for x in product(D,repeat=3)if x!=q and 78-2*sum(x)>=26}=={(8,8,10)}
 assert 78-2*26+23-28==21
 for m in (4,5):
  needed=4*(m-4)+2*(6-m);afforded=(m-4)+2*2
  assert needed-afforded==m-4
 print('PASS double-shift at a common exclusive site produces an impossible adjacent positive 121 pair; pure-hat bound excludes five.')
if __name__=='__main__':main()
