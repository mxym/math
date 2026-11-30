"""Verify four parametric 8-state/binary return windows using system libisl.
No pip packages. See README.md for notation, composition, and attribution.
"""
import ctypes as C
from ctypes.util import find_library

# State/symbol -> (write, direction, next), using standard 3-byte encodings.
TABLE = '1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1RA1RZ_0LH1RB_1RF0LD'
ops = TABLE.replace('_', '')
table = {q+str(s): ops[i:i+3] for qi,q in enumerate('ABCDEFGH')
         for s in (0,1) for i in (3*(2*qi+s),)}
U,V,K,I='01','11','011','1'
P='A0 B1'; Q='B0 C1 D1 G1'; S='C0 E1'
J='F0 A1 C1 D1 G1 B0 C1 D0 B0 C0 E1 C1 D0 B0 C0 E1 C0 E0'
symbols=dict(P=P,Q=Q,S=S,J=J)

def fixed_window(state, l, r, left_limit, right_limit, ticks):
    """Framed micro-run with the head starting at 0 and bits of l ending at -1."""
    tape = {i-len(l) for i,c in enumerate(l+r) if c=='1'}
    h=0
    for _ in range(ticks):
        assert left_limit <= h <= right_limit, (h,left_limit,right_limit)
        w,d,state=table[state+str(int(h in tape))]
        (tape.add if w=='1' else tape.discard)(h)
        h += 1 if d=='R' else -1
    left=range(min(tape|{h}),h); right=range(h,max(tape|{h})+1)
    bitword=lambda ran: ''.join(str(int(j in tape)) for j in ran)
    return state,h,bitword(left),bitword(right).rstrip('0')

def concrete():
    state,h,l,r=fixed_window('A','','',-100,100,85)
    assert (state,l,r)==('F',V+U+V*2+K,'')
    for p,t,w,delta,suffix in [(1,49,V+K+I+K,1,''),(2,40,V+K+K,-2,'001')]:
        # D scans the final 1 of the reset prefix; its right flank is arbitrary.
        got=fixed_window('D',V*p+U+I,'1',-35,0,t)
        assert got==( 'F',delta,w,suffix), got
    # Complete native even-register macro examples, not a substitute for induction.
    def bits(l,r): return int('0'+l,2),int('0'+r[::-1],2)
    def reg(c,d): return bits(V+U+I+V*c+K,'000'+U*d)
    for c,d in [(2,0),(2,2),(4,4),(8,2)]:
        q='F'; l,r=reg(c,d); goal=reg(d+10,c)
        for t in range(1,200000):
            z=table[q+str(r&1)]; w=int(z[0]);q=z[2]
            if z[1]=='R': l,r=(l<<1)|w,r>>1
            else: l,r=l>>1,((r>>1)<<2)|(w<<1)|(l&1)
            if q=='F' and (l,r)==goal: break
        else: raise AssertionError((c,d))
        print(f'R({c},{d}) -> R({d+10},{c}): {t} steps')
    print('blank prefix and fixed reset windows: OK')

# Affine triples represent coefficients of b, m, and the constant term.
def add(u,v): return tuple(i+j for i,j in zip(u,v))
def mul(k,u): return tuple(k*i for i in u)
def expr(u): return f'{u[0]}*b+{u[1]}*m+{u[2]}'
def count(label):
    if not label: return (0,0,1)
    return (int(label[0]=='b'),int(label[0]=='m'),int(label[1:] or 0))

lib=C.CDLL(find_library('isl') or 'libisl.so.23')
ptr=C.c_void_p
def api(name, result=ptr, argtypes=(ptr,ptr)):
    fn=getattr(lib,'isl_'+name);fn.restype=result;fn.argtypes=list(argtypes);return fn
ctx=api('ctx_alloc',argtypes=())()
read_map=api('map_read_from_str',argtypes=(ptr,C.c_char_p))
read_set=api('set_read_from_str',argtypes=(ptr,C.c_char_p))
map_copy=api('map_copy',argtypes=(ptr,)); map_union=api('map_union')
map_dom=api('map_intersect_domain'); map_inter=api('map_intersect')
lex_max=api('map_lexmax',argtypes=(ptr,)); map_empty=api('map_is_empty',C.c_int,(ptr,))
set_empty=api('set_is_empty',C.c_int,(ptr,))

def symbolic(name,src,domain,initial,final,clock,end,extra_forbidden=None):
    def parse(fn,txt):
        x=fn(ctx,txt.encode('ascii')); assert x is not None,txt;return x
    reads=[[],[]];writes=[[],[]];q='F';h=t=(0,0,0)
    for tok in src.split():
        p,_,rep=tok.partition(':'); N=count(rep); seq=symbols.get(p,p).split()
        start=q;length=len(seq); shift=sum(1 if table[s][1]=='R' else -1 for s in seq);offset=0
        for i,s in enumerate(seq):
            assert s[0]==q,(s,q)
            w,mv,q=table[s];written=int(w)
            ev=(f'exists j: 0<=j<{expr(N)} and TIM={expr(add(t,(0,0,i)))}+{length}*j'
                f' and x={expr(add(h,(0,0,offset)))}+{shift}*j')
            reads[int(s[1])].append(ev.replace('TIM','t'))
            writes[written].append(ev.replace('TIM','s'))
            offset+=1 if mv=='R' else -1
        if rep: assert start==q
        t=add(t,mul(length,N));h=add(h,mul(shift,N))
    assert (q,t,h)==('F',clock,end),(name,q,t,h)
    join=lambda formula:' or '.join('('+x+')' for x in formula)
    actual=join(reads[0]+reads[1]);prefix='[b,m]->'
    forbidden='x>=2*m+3' + (' or '+extra_forbidden if extra_forbidden else '')
    tail=parse(read_set,prefix+'{[t,x]: '+domain+' and ('+forbidden+') and ('+actual+')}')
    assert set_empty(tail)==1,(name,'read outside frame')
    for i in (0,1):
        neg='' if i else 'not '
        writes[i].append('s=-1 and '+neg+initial)
        reads[i].append('t='+expr(t)+' and '+neg+final)
    W=[parse(read_map,prefix+'{[t,x]->[s]: '+domain+' and s<t and ('+join(X)+')}') for X in writes]
    R=[parse(read_set,prefix+'{[t,x]: '+domain+' and ('+join(X)+')}') for X in reads]
    last=lex_max(map_union(map_copy(W[0]),map_copy(W[1])))
    for i in (0,1):
        bad=map_inter(map_copy(last),map_dom(W[1-i],R[i]))
        assert map_empty(bad)==1,(name,'wrong last writer for bit',i)
    print(f'{name}: exact clock {expr(t)}, head {expr(h)}, no wrong reads or writes')

def prove():
    initial='((-2*b-3<=x<=-4) or x=-2 or x=-1 or (2<=x<=2*m and x mod 2=0))'
    symb1='b=1 and m>=0'; base='F0 P:m A0 Q:m Q B0 C1 D1 G0 H1 '
    symbolic('bulk',base+'D1 G1 Q:b-2 B0 C1 D1 G0 H0 F0 A0 Q B0 C1 D0 B0 S C1 D0 B0 S S C1 D0 B0 S:b-1 C0 E0',
             'b>=2 and m>=0',initial,
             '(x=-2*b-6 or x=-2*b-5 or x=-2*b-3 or x=-2*b-2 or (-2*b<=x<=-6 and x mod 2=0) or x=-4 or x=-3 or (0<=x<=2*m+2 and x mod 2=0))',
             (6,6,32),(0,0,-2))
    symbolic('unit',base+'D1 G0 H0 F0 A0 Q B0 C1 D0 B0 S C1 D0 B0 S S C0 E0 J:m J J',
             symb1,initial,'(x=-8 or x=-7 or -5<=x<=2*m-1 or x=2*m+1 or x=2*m+2)',
             (0,24,71),(0,2,3))
    symbolic('decode U',base+'D0 B0 S C0 E0 J:m J J',symb1,
             '(x=-4 or x=-2 or x=-1 or (2<=x<=2*m and x mod 2=0))',
             '(-5<=x<=2*m-1 or x=2*m+1 or x=2*m+2)',(0,24,53),(0,2,3),'x < -5')
    symbolic('decode K',base+'D1 G0 H1 D1 G0 H0 F0 A0 Q B0 C1 D0 B0 S C1 D0 B0 S S C0 E0 F0 A0 Q B0 C1 D1 G0 H1 D0 B0 S C0 E0 J:m J J J J',
             symb1,'(x=-8 or x=-7 or x=-5 or x=-4 or x=-2 or x=-1 or (2<=x<=2*m and x mod 2=0))',
             '(-11<=x<=2*m-1 or x=2*m+1 or x=2*m+2)',(0,24,127),(0,2,3))

if __name__=='__main__':
    concrete()
    prove()
