"""Zhang, Yongxian. Exclude 12 full partners at the sole unpaired tip of load 11."""
from pathlib import Path
from itertools import combinations_with_replacement
from hashlib import sha256
import sys,json

def allowed(t,y,d,c,z):
    if t>12 or t==12 and (y or z<24 or c[5]):return False
    if not y or c[5] or 11<d+y:return False
    if z<9 and (t,y)!=(1,1):return False
    if t==11 and (y>=3 or z<(23,20,19)[y] or d!=10):return False
    if (t,y,d) in [(10,2,8),(10,3,8),(10,0,9)]:return False
    if t+y>14 and(t,y)!=(8,7):return False
    return True

def columns(port):
    rhs={'size':12,'t':81,'y':46,'d':64,'n':33,'a':22,'edge':26}
    cols=[];types=set()
    for (t,y,d,c),(z,_)in port.items():
        if not allowed(t,y,d,c,z):continue
        L=[i for i in range(1,5)for _ in range(c[i])]
        low=[max(0,2*i+1-d,i-t+y) for i in L]
        if any(l>min(i,y)for l,i in zip(low,L)) or sum(low)>2*y:continue
        T=(d,t==y)
        for n in range(1,5):
            if not c[n]:continue
            for a in range(max(0,2*n+1-d,n-t+y),min(n,y)+1):
                if not 0<=d-1-2*n+a<=4:continue
                if n-a>t-y or y-a>t-n:continue
                row={'size':1,'t':t,'y':y,'d':d,'n':n,'a':a,(T,'P'):2*y-a,(T,'C'):t-y-(n-a),(T,'out'):a,(T,'in'):2*(n-a)}
                for j in range(1,5):row[T,j]=c[j]-int(n==j)
                types.add(T);cols.append(row)
    nv=len(cols)
    for T,U in combinations_with_replacement(sorted(types),2):
        for j in range(1,5):
            for mode in (0,1,2):
                l=max(0,2*j+1-T[0]+int(not mode),j*T[1],int(mode==1))
                h=max(0,2*j+1-U[0]+int(not mode),j*U[1],int(mode==2))
                for u in range(l,j+1):
                    for v in range(h,j+1-u):
                        row={'edge':1}
                        def sub(t,k,w):row[t,k]=row.get((t,k),0)-w
                        for t,x in [(T,u),(U,v)]:
                            sub(t,j,1);sub(t,'P',x);sub(t,'C',j-u-v)
                        if mode:
                            left,right=(T,U)if mode==1 else (U,T)
                            sub(left,'out',1);sub(right,'in',1)
                        cols.append(row)
    return cols,rhs,nv
def check():
    if not __debug__:raise RuntimeError("enable assertions")
    here=Path(__file__).resolve().parent
    prior=Path(sys.argv[1])if len(sys.argv)>1 else here.parent/'2027-01-02-ordinary-no-uniform-four-edge'
    src=(prior/'port.py').read_bytes()
    assert sha256(src).hexdigest()=='e5b07cf5ad055694371e0641ca1c7395dc1271922f20cdb8b9fc45daa1a05fe4'
    ns={}
    assert src.count(b'key=(t,y)')==1
    exec(src.replace(b'key=(t,y)',b'key=(t,y,s,c)'),ns)
    Z,rhs,nv=columns(ns['port']())
    w=json.loads((here/'price.json').read_bytes())
    labels={str(k)for r in Z for k in r}
    assert set(w)<=labels and all(type(x)==int and x!=0 for x in w.values())
    value=lambda r:sum(w.get(str(k),0)*v for k,v in r.items())
    pay=value(rhs)
    low=min(map(value,Z))
    assert (nv,len(Z)-nv,len(w),pay)==(2247,1029,39,-6) and low>=0
    print('PASS',nv,'tip columns',len(Z)-nv,'edge columns',len(w),'multipliers',low,'minimum',pay,'target')
if __name__=='__main__':check()
