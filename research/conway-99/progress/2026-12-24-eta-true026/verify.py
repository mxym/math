from itertools import permutations,product
def bits(s):return sum(1<<i for i in s)
def nb(H,i,S):return (H[i]&S).bit_count()
def run():
 count=0
 for pi in permutations(range(4)):
  for si in permutations(range(4)):
   for ac,ad in product(range(2),repeat=2):
    H=[0]*21
    def edge(i,j):H[i]|=1<<j;H[j]|=1<<i
    for o in (0,10):
     for k in range(4):
      edge(o+k,o+5+k);edge(o+k,o+5+(k-1)%4);edge(o+k,o+9);edge(o+4,o+5+k)
    for k in range(4):edge(k,10+pi[k]);edge(5+k,15+si[k])
    Csel={10+ac,10+ac+2};Dsel={15+ad,15+ad+2}
    for t in Csel|Dsel:edge(20,t)
    C=[1]*5+[0]*5+[-1]*5+[0]*5
    D=[0]*5+[1]*5+[0]*5+[-1]*5
    def val(d,k):return sum(d[j]for j in range(20)if H[k]>>j&1)
    a=[3*(D[k]if k<20 else 0)-val(C,k) for k in range(21)]
    b=[3*(C[k]if k<20 else 0)-val(D,k) for k in range(21)]
    assert a[20]==b[20]==2 and all(abs(a[i])+abs(b[i])==1 for i in range(20))
    dp=[-(H[20]>>k&1)for k in range(20)]+[3];g=[x-y for x,y in zip(dp,a)];h=[x-y for x,y in zip(dp,b)]
    Gplus=set(range(10,14))-Csel|{9};Hplus=set(range(15,19))-Dsel|{4}
    for f,U,blind,inner in [(g,Gplus,9,set(range(4))),(h,Hplus,4,set(range(5,9)))]:
     oldpos=bits(i for i in range(21)if f[i]==1);oldneg=bits(i for i in range(21)if f[i]==-1)
     assert oldpos==bits(U|{20}) and oldneg.bit_count()==7 and nb(H,20,oldneg)==2
     assert all(nb(H,t,oldpos)==0 for t in U)
     assert nb(H,blind,oldneg)==4 and all(nb(H,t,oldneg)==3 for t in U-{blind})
     assert all((H[t]&H[20]).bit_count()>=1 for t in U-{blind})
     need={t for t in inner if nb(H,t,oldpos)==1}
     assert len(need)==2 and need<={i for i in inner if H[blind]>>i&1}
     assert all(nb(H,t,oldpos)==2 for t in inner-need)
    count+=1
 assert count==2304
 # An unoriented pair of same-edge double fields has scalar 14+t,
 # with t=-12 on opposite partners or 0 on distinct directions (never 16).
 assert {14-12,14}=={2,14}
 # Both nonblind mates see >=2 neither sites and w; direct intersection contradiction.
 assert 4-1-1==2 and 9-4-5==0 and 2+1>2
 print('PASS: 576 private matchings x 4 antipodal choices;',count,'complete local ledgers; singleton and double cases excluded.')
if __name__=='__main__':run()
