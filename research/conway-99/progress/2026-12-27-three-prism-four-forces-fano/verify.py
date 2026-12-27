from itertools import combinations,product
def main():
 s=(0,3,5,6)
 def eq(a,b):return [k for k in range(3) if not (a^b)>>k&1]
 assert all(sorted(eq(a,b)[0]for b in s if a!=b)==[0,1,2]for a in s)
 for u in combinations(s,2):
  v=[a for a in s if a not in u]
  j,=eq(*u);k,=eq(*v);assert j==k and (u[0]>>k&1)!=(v[0]>>k&1)
 assert [(d,7-2*d) for d in range(4) if 7-2*d>=4]==[(0,7),(1,5)]
 assert 10-7<4 and 9%2==1
 print("PASS | 4 exceptional orientations | 6 alternate splits | 4 hats > 3 | odd order 9")
if __name__=='__main__':main()
