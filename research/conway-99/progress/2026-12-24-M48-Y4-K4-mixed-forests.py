from itertools import product
import json
def build(conf):
    a,b,c,d,U0,U1,U2,U3=conf
    bins=[('p',1,0,0,4,1),('S',12,0,0,3,1),('O',24,0,0,0,-1)]
    for t,(r,u,N,m,k) in enumerate([(1,1,15,U0,a),(-1,-1,15,U1,b),(1,-1,16,U2,c),(-1,1,16,U3,d)]):
        for j,h in enumerate((m,N-m-k,k)):
            if h:bins.append((str(t)+':'+str(j),h,r,u,j,0))
    n=[v[1] for v in bins];N=len(n);P=[(i,j)for i in range(N)for j in range(i,N)]
    R,U,K,F=[[z[t]for z in bins]for t in (2,3,4,5)]
    one=[1]*N; I=[int(v==1)for v in F]
    z=[int(f==0 and k==0)for f,k in zip(F,K)];s=[int(f==0 and k==1)for f,k in zip(F,K)]
    e=lambda a:[int(x==a)for x in range(N)]
    def coeff(v,w):
        return [v[i]*w[j]+(v[j]*w[i]if i!=j else 0)for i,j in P]
    eq=[]
    for w,T in [(one,[14]*N),(F,[-4*f-2 for f in F]),(R,[-4*r for r in R]),(U,[-4*r for r in U]),(K,[16-4*k for k in K])]:
        for i in range(N):eq.append((coeff(e(i),w),n[i]*T[i]))
    for v,w,total in [(I,z,56),(e(0),z,8),(I,s,48),(e(2),e(2),30),(e(0),e(2),6),(e(1),e(2),72)]:eq.append((coeff(v,w),total))
    hi=[]
    for i,j in P:
        v=min(n[i]*(n[j]-int(i==j)),14*min(n[i],n[j]))
        if (F[i]==1 and F[j]==1)or(i==0 and F[j]==0 and K[j]>=1)or(F[i]==1 and F[j]==0 and K[j]==2):v=0
        hi.append(v)
    assert sum(n)==99 and [sum(x*y for x,y in zip(n,w)) for w in [F,R,U,K]]==[-11,0,0,88]
    return n,P,coeff,eq,hi
def dot(u,v):return sum(x*y for x,y in zip(u,v))
def price(conf,eqs,cert):
    n,P,coeff,eq,hi=build(conf);q=len(P);G=[0]*q;dd=0
    for j,t in eqs:
        row,rhs=eq[j];G=[x+t*y for x,y in zip(G,row)];dd+=t*rhs
    for w,v,t in cert:
        assert len(v)==len(w)==len(n) and t>0
        row=coeff([2*x+1 for x in v],w);row=[x+y for x,y in zip(row,coeff(w,w))]
        rhs=12*dot(n,[x*x for x in w])+2*dot(n,w)**2+dot(n,[x*(x+1)for x in v])
        G=[x+t*y for x,y in zip(G,row)];dd+=t*rhs
    lo=dot(hi,[min(x,0)for x in G])
    return dd,lo
def conf(a):return (a,a,3-a,3-a,8,8,2,2)

def main():
    rows=[[2,[[0,15],[1,-261],[2,-15],[3,384],[4,231],[5,102],[6,684],[7,387],[8,162],[9,-312],[10,-393],[12,-240],[13,-393],[18,354],[19,201],[20,72],[21,828],[22,387],[23,18],[24,-42],[25,-123],[28,-153],[29,-30],[30,-50],[33,245],[34,75],[35,-83],[36,-275],[37,-61],[38,117],[40,8],[43,18],[44,-26],[45,-55],[47,-15],[48,235],[49,60],[50,-103],[51,-265],[52,-56],[53,117],[55,3],[56,-46],[58,13],[61,39],[63,-174],[64,-126],[65,-30],[66,-480],[67,-240],[69,88],[70,100],[71,52],[72,62],[73,110],[74,62],[75,-117],[76,165],[77,6],[78,15],[80,6]],[[[0,1,0,0,0,0,0,0,0,1,1,0,1,1,0],[2,3,7,4,4,2,4,4,2,8,7,4,7,7,4],18],[[0,0,0,0,0,0,1,0,-1,0,0,0,0,0,0],[2,1,1,-1,2,5,0,-1,-1,0,0,2,0,0,2],48]],-492,-288],[3,[[2,-18],[3,550],[5,-4],[6,3158],[7,116],[8,-64],[9,-7],[10,-30],[11,-122],[12,-146],[16,1192],[17,88],[19,6566],[20,181],[21,25],[26,62],[27,-80],[28,7],[29,566],[30,69],[31,-156],[32,-2595],[33,36],[34,45],[35,-8],[37,-90],[38,-82],[39,82],[40,-52],[41,36],[42,644],[43,130],[44,-118],[45,-2566],[46,40],[47,40],[52,110],[54,24],[55,-722],[57,-58],[58,-4436],[59,-166],[60,-10],[65,-18],[66,-133],[67,6],[68,18],[69,252],[70,-53]],[[[0,0,0,0,0,0,1,0,0,0,0,0,0],[2,1,1,0,3,4,0,0,0,0,0,0,0],426],[[0,0,0,1,0,-1,0,0,0,0,0,0,0],[2,1,1,0,-1,-2,-2,2,3,0,0,-1,0],49],[[0,0,0,0,0,1,0,0,0,0,0,0,0],[0,0,0,0,0,1,1,0,0,0,0,0,0],42],[[0,0,0,0,0,0,1,0,0,0,0,0,0],[4,1,1,1,2,4,0,0,0,0,0,0,0],676],[[0,0,0,1,0,0,0,1,1,0,0,0,0],[4,1,2,3,2,1,1,3,6,0,1,0,1],20],[[1,0,0,-1,0,0,0,0,0,0,0,0,0],[-4,-2,-2,0,-1,-1,-1,-3,-6,0,-1,0,-1],110],[[0,0,0,1,1,1,0,0,0,0,0,0,0],[4,2,2,0,0,1,4,4,5,0,1,0,1],8],[[0,0,0,0,0,0,1,0,0,0,0,1,1],[4,3,3,2,4,7,1,1,2,4,5,0,1],16],[[0,0,0,0,0,0,1,0,0,1,1,0,0],[4,3,3,2,4,7,1,1,2,0,1,4,5],8]],-3224,-876]]
    for a,eqs,ms,b,c in rows:
        rhs,lower=price(conf(a),eqs,ms);assert (rhs,lower)==(b,c) and lower>rhs
        print('same-color doubles',a,'bins',len(build(conf(a))[0]),'integer moment tests',len(ms),'upper',rhs,'lower',lower,'gap',lower-rhs)
    print('PASS: both remaining dual-mixed-small cases are impossible.')
if __name__=='__main__':main()
