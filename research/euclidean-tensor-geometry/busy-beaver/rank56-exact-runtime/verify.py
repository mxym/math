"""Independent check of maxilism’s published exact rank-56 clock, with the uniform error bound."""
from functools import lru_cache
U,V,K='01','11','011'
D,T=U*4,V*2
table='1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1LH1RZ_0LC1RB_0LE0LB'
ops=table.replace('_','')
def up(r,x): return 96*x*x+208*r*x+352*x+184*r+256
def feedback(r,x): return 96*x*x+416*r*x+1104*x+244*r+689
def terminal(r,x): return 96*x*x+208*r*x+464*x+140*r+371
@lru_cache(None)
def blocks(r,p,x):
    """Returns (register, printed ticks). Literal arithmetic intended ONLY for small inputs."""
    if r==0: return x+p,0
    c=0
    for _ in range(p):
        c+=up(r,x)
        x,d=blocks(r-1,2*x+2,0)
        c+=d
    return x,c
def seed_word(r,p): return V+U+D*p+T*r+V+K
def mprefix(l,r,q='F'):
    return q,int('0'+l,2),int('0'+r[::-1],2)
def run(n,l='',r='',q='F'):
    q,l,r=mprefix(l,r,q)
    for _ in range(n):
        i=6*(ord(q)-65)+3*(r&1)
        w,d,q=ops[i:i+3];w=int(w)
        if d=='R':l=(l<<1)|w;r>>=1
        else:r=((r>>1)<<2)|(w<<1)|(l&1);l>>=1
    return q,l,r
def admissible(r,p,x):
    y,c=blocks(r,p,x)
    return 0 <= (c-32*(y*y-x*x))*4**r <= 4096*(4**r-3**r)*(y-x)
def check():
    for k in range(1,6):
      for x in range(5):
        around=T*k+D*x+V+K
        target=T+D*(2*x+2)+T*(k-1)+V+K
        # Two guaranteed old F-leftguard bits next to K are internal to the window.
        assert run(up(k,x),D+around)==mprefix(target,'')
        assert run(feedback(k,x),V+U+around)==mprefix(V+U+T+U*(2*k+8)+T*(4*x)+V+K,'')
        target=mprefix(V*2+U+'1'+V*(8*x+8)+K,'1'+U*(2*k-1))
        assert run(terminal(k,x),V+U+T+U*2+around)==target
        assert run(1,bin(target[1])[2:],bin(target[2])[2:][::-1],target[0])[0]=='Z'
    for k,p,x in [(0,3,2),(1,3,0),(1,2,1),(2,1,0),(2,1,1),(3,0,0)]:
        y,t=blocks(k,p,x)
        assert run(t,D*p+T*k+D*x+V+K)==mprefix(T*k+D*y+V+K,'')
        if k: assert admissible(k,p,x)
    assert run(35243)==mprefix(seed_word(56,2),'')
    assert up(56,0)==10560
    assert run(45803)==mprefix(V+U+D+T+D*2+T*55+V+K,'')
    for k,p,x in [(1,20,3),(2,2,0),(2,1,4),(3,1,0)]:
        assert admissible(k,p,x)
    for a,b in [(56,56),(56,100),(100,100),(70,300)]:
        for c in [3000*b*b,30000*b*b]:
            # Polynomial reconstruction of all upper residuals, with the uniform coefficient 4096.
            direct=35243+32*a*a+4096*a+feedback(56,a)+32*b*b+4096*b+feedback(4*a+1,b)+32*c*c+4096*c+terminal(4*b,c)+1
            K0=128*c*c+(832*b+464)*c
            excess=4096*c+128*a*a+128*b*b+1664*a*b+29472*a+6176*b+50901
            assert direct-K0==excess and excess<4097*c
            assert (direct-(16*c+8*b+24)**2//2)<(704*b+4177)*c
    for r in range(2,41):
        for x in range(51):
            assert 256*r*(8*x*x+16*x+6) >= 128*x*x+(208*r+352+4096)*x+184*r+256
    print('75 physical macro clocks, six block programs, real halt, and the 35,243/45,803 blank checkpoints passed; uniform-bound coefficient and application checks passed.')
if __name__=='__main__':check()
