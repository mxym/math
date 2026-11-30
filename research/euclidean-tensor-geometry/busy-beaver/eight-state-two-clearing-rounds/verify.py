"""Eight-state binary double-round evaluator, exact local certificates."""
from itertools import product
U='01'
T='1RC1RA_1RA0RG_0RD1LH_0LE0LD_0LF1LE_1RB1LF_0LD0RA_1RZ1LC'.split('_')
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
def loop(j):
    return ('1010','0'+'1'*j+'000001000','E',8*j+41,'E','1101010','0'+'1'*(j+1)+'00000')
def die(j):
    return ('0'+'110'*3+'1010','0'+'1'*j+'0000011','E',10*j+123,'Z')
def pump(rule,j,delta):
    a=rule(j);b=rule(j+1);x,h,v,cr=film(*a);y,H,V,Cr=film(*b)
    inp=b[0]+b[1];head=len(b[0]);small=a[0]+a[1]
    for i in range(len(v)+1):
        if not (head < i < len(inp) and i+1<len(Cr)):continue
        if Cr[i]!=Cr[i+1] or V[i]!=delta or inp[:i]+inp[i+1:]!=small:continue
        if y[:i]+y[i+1:]!=x or H-int(H>i)!=h:continue
        if i==H:continue
        return i
    raise AssertionError(('unable to pump',rule.__name__,j))
def E(k,R):return '10'*(2*k-1)+'11001','1100'+R
def K(ds,a,b):return '0'+'1'*(2*b+1)+'00'+'1'*(2*a)+'00'+''.join('1'*(2*x)+'00' for x in ds)+'1'
def native(q,t,l='',r=''):
    L=int('0'+l,2);R=int('0'+r[::-1],2);head=0
    for tt in range(t):
        s=R&1;w,d,q=T[ord(q)-65][3*s:3*s+3];w=int(w)
        if d=='R':L=(L<<1)|w;R>>=1;head+=1
        else:R=((R>>1)<<2)|(w<<1)|(L&1);L>>=1;head-=1
        if q=='Z':assert tt+1==t
    return q,L,R,head
def checks():
    swap=lambda c:{'A':'C','C':'A'}.get(c,c)
    code='_'.join(''.join(swap(x) for x in T[ord(swap(q))-65]) for q in 'ABCDEFGH')
    assert code=='0RD1LH_1RC0RG_1RA1RC_0LE0LD_0LF1LE_1RB1LF_0LD0RC_1RZ1LA'
    assert (5*3**21-9)//2==26150883003
    assert native('C',211)[:3]==('E',0,int(K([1,1],1,0)[::-1],2))
    l,r=E(2,''); # Right tape at +2 and later is never accessed.
    # The left alphabet is blank-padded, and the first two literal right cells are '11'.
    # End head is -40, just before the modeled window. Native for populations + film for isolation.
    full='0'*(39-len(l))+l
    obtained,h,_,_=film(full,'11','C',858,'E')
    assert h==-1
    for n in range(6):
        l,r=E(2,'1100'*n+'1')
        assert native('C',858,l,r)==('E',0,int(K([13,3,0]+[1]*n,0,0)[::-1],2),-40)
    film('01011001','1','C',28,'C','1001','10001')
    film('00001001','1','C',46,'E','1010','01100')
    film(*loop(2))
    print('One-cell cut-and-paste witnesses:',pump(loop,3,8),pump(die,5,10))
    for k in range(4,20):
        l,r=E(k,'1100'*3+'1')
        assert native('C',4*k*k+83*k+130,l,r)[0]=='Z'
    print('Literal 211/858-step entries, extracted local windows, parametric terminal and real halt passed.')
checks()
