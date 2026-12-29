from itertools import product
def types(s):
 n=sum(s)
 return (int(n==4),int(n>=3),int(s[0] and s[2])+int(s[1] and s[3]))
def main():
 for q in product((0,1,2),repeat=4): # non-double, load-one double, load>=2 double
  old=types([u>=1 for u in q]);new=types([u==2 for u in q])
  assert all(0<=a-b<=q.count(1) for a,b in zip(old,new))
 for k in range(9):assert k==2+max(0,k-2)-max(0,2-k)
 for g in range(0,2773,2):
  S=3094-g
  assert 9702-3*g-4*S==g-2674
  for R in (max(0,2674-g),max(0,2674-g)+1,6*693):
   D=R+g-2674
   assert D>=0
   inc=(3*g-7994-D+3*R,g-2450-D+R,2*g-4900-D+2*R)
   assert inc==(2*(g+R)-5320,224,g+R-2226)
   assert all(a>=b for a,b in zip(inc,(28,224,448)))
 print('PASS 81 side signatures, nine load identities, 1387 even populations; F4+3R>=28, F3+R>=224, P+2R>=448.')
if __name__=='__main__':main()
