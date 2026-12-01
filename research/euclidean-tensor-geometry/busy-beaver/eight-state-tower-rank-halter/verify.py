"""Eight-state blank halter with recycled tower rank: arithmetic interfaces and exact films."""
T='1RC1RA_1RA0RG_0RD0RH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ0RD'.split('_')
def film(l,r,q,t,goal,l1=None,r1=None,halo=0):
    a=list(l+r);h=len(l);v=[0]*len(a);cross=[[] for _ in range(len(a)+1)]
    for u in range(t):
        assert 0<=h<len(a),(u,t,h,len(a))
        v[h]+=1;b=int(a[h]);z=T[ord(q)-65][3*b:3*b+3];a[h]=z[0];d=1 if z[1]=='R' else -1;q=z[2]
        cross[h+int(d>0)].append((d,q));h+=d
        if q=='Z':assert u+1==t
    assert q==goal,(q,goal)
    if l1 is not None:assert h==len(l1) and ''.join(a)==l1+r1,(h,len(l1),''.join(a),l1+r1)
    return ''.join(a),h,v,cross
def K(ds,a,b):return '0'+'1'*(2*b+1)+'00'+'1'*(2*a)+'00'+''.join('1'*(2*x)+'00' for x in ds)+'1'
def native(q,t,l='',r=''):
    L=int('0'+l,2);R=int('0'+r[::-1],2);head=0
    for tt in range(t):
        s=R&1;w,d,q=T[ord(q)-65][3*s:3*s+3];w=int(w)
        if d=='R':L=(L<<1)|w;R>>=1;head+=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1;head-=1
        if q=='Z':assert tt+1==t
    return q,L,R,head

STANDARD='0RD0RH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ0RD'
def swap(c):return {'A':'C','C':'A'}.get(c,c)
assert '_'.join(''.join(swap(c) for c in T[ord(swap(q))-65]) for q in 'ABCDEFGH')==STANDARD
assert sum(row[x+2]=='Z' for row in T for x in (0,3))==1
assert (5*3**21-9)//2==26150883003
assert (26150883002-2)//2==13075441500
def cp(k):
    l='10'*(2*k-1)+'11001' if k else '1001'
    return film('0'+l,'110011','C',8*k+33,'E')
def cf(k):return '0'+('10'*(2*k-1)+'11001' if k else '1001')+'110011'
assert native('C',211)[:3]==('E',0,int(K([1,1],1,0)[::-1],2))
for k in range(5):
    x,h,vis,cut=cp(k)
    assert x==('100'+'1100'*(k-1)+'1'*9+'00' if k else '0'+'1'*8+'00')
    if k:assert h==-1
    else:assert h==0
k=2;x,h,vis,cut=cp(k)
assert cf(2)[1:5]=='1010' and x[1:5]=='0011' and cut[1]==cut[5] and sum(vis[1:5])==8
assert (cf(2)[:1]+cf(2)[5:],x[:1]+x[5:])==(cf(1),cp(1)[0])
assert film('011001','111','C',20,'Z')[:2]==('100101000',6)
assert film('1011','010','F',9,'F')[:2]==('1011100',-1)
assert film('1','010','F',6,'E')[:2]==('1100',-1)
for p in (2,4,6,8,10):
    r='0'+'1'*p+'0'*6+'1'
    goal='0'+'11'+'00'+'111'+'00'+'1100'*(p//2)+'1'
    L=0;R=int(r[::-1],2);q='E';head=0
    for t in range(1,50000):
        v=R&1;w,d,q=T[ord(q)-65][3*v:3*v+3];w=int(w)
        if d=='R': L=(L<<1)|w;R>>=1;head+=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1;head-=1
        if q=='E' and L==0 and R==int(goal[::-1],2):break
        assert q!='Z'
    else:raise AssertionError(p)
    print('even-END p, ticks',p,t)
print('blank, general 4-cell selector, 20-tick halt, even-END local windows passed')

def runs(v):
    return '00'.join('1'*x for x in v)
def test_orbit(raw, goal, bound=75000):
    # Raw R starts on the leading 0. Goal is (state,left_far_to_near,right_near_to_far).
    q='E';L=0;R=int(('0'+raw)[::-1],2)
    g,l,r=goal;gl=int('0'+l,2);gr=int('0'+r[::-1],2)
    for t in range(bound+1):
        if (q,L,R)==(g,gl,gr):return t
        assert q!='Z' and (q!='C' or R%2==0), (t,q,L,R,goal)
        w,d,q=T[ord(q)-65][3*(R&1):3*(R&1)+3];w=int(w)
        if d=='R':L=(L<<1)|w;R>>=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1
    raise AssertionError(('no macro endpoint',raw,goal))
def CL(j):return '10'*(2*j-1)+'11001' if j else '1001'
for j in range(4):
    for B in (j+1,j+2,j+5):
        for d in (2,5):
            R='101101';prefix='1'*(2*B+1)+'0'*(4+2*j)+'1'
            test_orbit(prefix+'0000'+'1'*d+'00'+R,('C',CL(j),runs([2,2*B+6-2*j,d-2])+'00'+R))
            test_orbit(prefix+'00'+'1'*d+'00'+R,('C',CL(j),runs([2*B+8-2*j,d-2])+'00'+R))
for p in (4,5,8,13):
    tail='10101'
    for j in (0,1):
        test_orbit('1'*p+'0'*(4+2*j)+'11'+tail,('E','', '0'+runs([1]+[2]*j+[p+5-2*j])+'00'+tail))
print('Both singleton folds and generalized R23 interfaces agree with ordinary execution.')
