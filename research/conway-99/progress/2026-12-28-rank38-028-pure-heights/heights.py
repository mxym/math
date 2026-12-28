from itertools import combinations,product
R=(53,77,83,106,154,166,169,212)
T=tuple(sum(1<<i for i,z in enumerate(R) if z>>j&1) for j in range(8))
def core(X):
 edges={(i,j) for i,j in combinations(range(8),2) if (X[i]&X[j]).bit_count()==1}
 assert len(edges)==8 and all(sum(i in ij for ij in edges)==2 for i in range(8))
 assert not any(all((a,b) in edges for a,b in combinations(ijk,2)) for ijk in combinations(range(8),3))
 for p,q in edges:
  n=[(X[p]>>j&1)+(X[q]>>j&1) for j in range(8)];assert sorted(n)==[0]+[1]*6+[2]
 assert 83-8-(8*10-2*8)==11
def main():
 core(R);core(T)
 for e in range(5):
  assert 152-e-8*(8+e)==88-9*e
  assert 88-9*e-2*(72-2*e)+69==13-5*e
  assert 98-9*e-(140-4*e)+71==29-5*e
 assert 13>4+7 and 29-5*4>=6>29-5*5
 for m in range(3):assert (4-m<=2)==(m==2)
 for a,b in product(range(3),repeat=2):
  assert 29-5*4-6-(2+a+b)==1-a-b
 for hf,hg,u in product(range(3),range(3),range(2)):
  if u and (min(hf,hg)==0 or max(hf,hg)==2):continue
  if hf==hg==2:continue
  h=hf+hg-u
  assert (h-1)*(h-2)//2==int(hf==hg==0 or sorted((hf,hg))==[1,2])
 print('PASS: both 016 orientations; 13-5e, 29-5e, e=0, e<=4, and equality constraints at e=4.')
if __name__=='__main__':main()

