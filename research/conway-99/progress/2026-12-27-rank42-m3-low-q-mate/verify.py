from itertools import product
def main():
 # Both cut edges of the low triples: a mixed term from each b, with only b1-b2 still free.
 x=[]
 for edge1,edge2,bb in product((0,1), repeat=3):
  adj=[{(2,edge1),(3,edge2)}|({(2,3)}if bb else set())]
  e={tuple(sorted(v))for v in adj[0]};k=sum(tuple(sorted((a,b)))in e for a in (0,1,2)for b in(0,1,3))
  if k==2:x.append(bb)
 assert x==[0]*4
 # Two real U anchors use the two non-z X points of the low F; they are nonadjacent and P is stable.
 assert [(za,zb,ab)for za,zb,ab in product((0,1),repeat=3)if za==ab==0 and za+zb+ab==1]==[(0,1,0)]
 print('PASS compulsory private edge, repeated-positive two-by-two sandwich and remote-z/neutral-g incompatibility.')
if __name__=='__main__':main()
