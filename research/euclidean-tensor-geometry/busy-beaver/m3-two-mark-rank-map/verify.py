"""Independent exact clock and tape certificates (n>=1). Needs system libisl. See README."""
import ctypes as c
lib=c.CDLL('libisl.so.23')
ptr=c.c_void_p
def api(name, rest=ptr, args=(ptr,ptr)):
 f=getattr(lib,'isl_'+name); f.restype=rest;f.argtypes=list(args);return f
ctx=api('ctx_alloc',args=())()
read=api('set_read_from_str',args=(ptr,c.c_char_p))
copy=api('set_copy',args=(ptr,)); inter=api('set_intersect');minus=api('set_subtract');union=api('set_union')
coal=api('set_coalesce',args=(ptr,)); empty=api('set_is_empty',c.c_int,(ptr,))
def make(conds):
 expr=' or '.join('('+z+')' for z in conds) or 'false'
 st=read(ctx,('[n]->{[x]:n>=1 and ('+expr+')}').encode()); assert st,expr
 return coal(st)
def idem(a,b):return empty(minus(copy(a),copy(b)))==1 and empty(minus(copy(b),copy(a)))==1
T='1RB0LC_1LC1RA_1RE0LD_0RB0LG_1RF0RC_1RA1RZ_0LC1RB'.replace('_','')
OP=[T[i:i+3]for i in range(0,len(T),3)]

# Each phase stores (micro-site word, mode): 1 = once; 0 = n-1 copies.
# A/B are A0/A1, C/D are B0/B1, ... M/N are G0/G1.
LONG_PHASES=[["KACFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHMF",1],["GCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHMF",0],["HMFGCEJEIKACFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFGCEJFGCEJEJEJEJEIKADADADADADADA",1],["DADADADA",0],["CFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",1],["BFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",0],["ACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",1],["BFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",0],["ACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCF",1],["HNCFHNCFHNCFHNCF",0],["GCEJFGCEJEJEJEJEJEJEJEJEJE",1],["JEJEJEJE",0],["IKADADADADACFHNCFHNCFHNCFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMF",1],["GCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHMF",0],["HMEIKACFHNCFHMEIKADADACFHNCFHNCFHNCFHMEIKADADADADBFHNCFHNCFHNCFHNCFHNCFGCEJFGCEJEJEJEJEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKACFHNCFHMFHNCFHNCFHNCFHNCFHNCFGCEJFGCEJEJEJEJEJEIKADADADADADADADADADADA",1],["DADADADA",0],["CFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",1],["BFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",0],["ACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",1],["BFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIK",0],["ACFHNCFHMFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFHNCFGCEJFGCEJEIKADADADADADADADADADADADADA",1],["DADADADA",0],["CFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFHNCFGCEJFGCEJEIKADADADADADADADADADADADADADADA",1],["DADADADA",0],["CFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFH",1],["NCFHNCFHNCFHNCFH",0],["MFHNCFGCEJFGCEJEIKADADADADADADADADADADADADADADADAD",1],["ADADADAD",0],["BFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCFHNCF",1],["HNCFHNCFHNCFHNCF",0],["GCEJFGCEJEJEJEJEJEJEJEJEJEJEJEJEJEJEJEJEJE",1],["JEJEJEJE",0],["IKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEIKBFHNCFGCEJFGCEJEI",1]]

def certify(name,P,initial,final,clock,head,forbidden=()):
 S=make(initial)
 A=B=clock_a=clock_b=0;q='F'
 for ii,(w,fixed) in enumerate(P):
  turns='1' if fixed else 'n-1'
  start=q;offs=0;access=[];last={}
  for char in w:
   i=ord(char)-65; assert i//2==ord(q)-65
   v,d,q=OP[i];v=int(v);access.append((offs,i%2,v));last[offs]=v
   offs+=1 if d=='R' else -1
  if not fixed:assert start==q and offs!=0,(ii,start,q,offs)
  def coord(p,alts):
   if fixed:return f'x={A}*n+{B+p}'
   return f'exists j: 0<=j<{turns} and x={A}*n+{B+p}+{offs}*j'+(' and '+alts if alts else '')
  if forbidden:
   cells=make([coord(p,'') for p in last]); bad=make(forbidden)
   assert empty(inter(cells,bad))==1,(name,ii,'escaped frame')
  rd=[[],[]];wr=[[],[]];already={}
  for p,v,wb in access:
   if p in already:assert already[p]==v,(ii,'within',p)
   elif fixed: rd[v].append(coord(p,''))
   else:
    ks=[(u-p)//offs for u in last if (u-p)%offs==0 and (u-p)//offs>0]
    k=min(ks) if ks else None
    if k:assert last[p+k*offs]==v,(ii,'previous loop',p,v,k)
    rd[v].append(coord(p,'j<'+str(k) if k else ''))
   already[p]=wb
  for p,wb in last.items():
   ks=[] if fixed else [(p-u)//offs for u in last if (p-u)%offs==0 and (p-u)//offs>0]
   wr[wb].append(coord(p,'j+'+str(min(ks))+'>='+turns if ks else ''))
  r0,r1=map(make,rd);w0,w1=map(make,wr)
  assert empty(inter(copy(S),r0))==1,(ii,'expected zero')
  assert empty(minus(r1,copy(S)))==1,(ii,'expected one')
  assert empty(inter(copy(w0),copy(w1)))==1,(ii,'overlapping final writers')
  S=coal(union(minus(S,w0),w1))
  if fixed:B+=offs;clock_b+=len(w)
  else:A+=offs;B-=offs;clock_a+=len(w);clock_b-=len(w)
 
 assert (q,A,B,clock_a,clock_b)==('F',*head,*clock),(name,q,A,B,clock_a,clock_b)
 assert idem(make(final),S),(name,'whole tape')
 print(f'{name}: exact clock {clock_a}*n+{clock_b}, head {A}*n+{B}; all n>=1')

def phases(s):
 names='ABCDEFG'
 macro={'P':'A0 B1','Q':'B0 C1 D1 G1','S':'C0 E1'}
 out=[]
 for item in s.split():
  w,_,rep=item.partition(':')
  word=''.join(chr(65+2*names.index(x[0])+int(x[1])) for x in macro.get(w,w).split())
  out.append((word,int(not rep)))
 return out

def main():
 # In these first two tests, m=n-1, so m ranges over all nonnegative integers.
 certify('gap pair',phases('F0 P:m A0 Q:m Q B0 C1 D1 G0 C0 E0'),
   ['x=-2','x=-1','2<=x<=2*n-2 and x mod 2=0'],
   ['x=-4','x=-3','0<=x<=2*n and x mod 2=0'],(6,6),(0,-2),['x < -4','x >= 2*n+1'])
 certify('last marker',phases('F0 P:m A0 Q:m Q Q B0 C1 D0 B0 S C1 D0 B0 S:m S S S C0 E0'),
   ['x=-6','x=-3','x=-2','x=-1','2<=x<=2*n-2 and x mod 2=0'],
   ['x=-6','x=-4','x=-3','-1<=x<=2*n-1 and x mod 2=1','x=2*n+1','x=2*n+2'],
   (8,19),(2,3),['x < -6','x >= 2*n+3'])
 certify('six-V exterior reset',phases('F0 P:m A0 Q:m Q B0 C1 D1 G0 C1 D1 G1 Q Q Q Q B0 C1 D1 G0 C0 E0 F0 P P P P P A0 Q Q Q Q Q Q B0 C1 D1 G0 C0 E0 F0 P P P P P P P A0 Q Q Q Q Q Q Q Q B0 C1 D1 G0 C0 E0 F0 P P P P P P P P P A1 C1 D1 G1 Q Q Q Q Q Q Q Q Q B0 C1 D0 B0 S C1 D0 B0 S S S S S S S S S S C0 E0'),
   ['-15<=x<=-4','x=-2','x=-1','2<=x<=2*n-2 and x mod 2=0'],
   ['x=-22','x=-21','-19<=x<=-3 and x mod 2=1','x=-1','x=0','2<=x<=2*n and x mod 2=0'],
   (6,215),(0,1),['x>=2*n+1'])
 certify('register canonicalization',LONG_PHASES,
   ['x=-8*n-7','x=-8*n-5','x=-8*n-4','-8*n-2<=x<=-4 and x mod 2=0','x=-2','x=-1'],
   ['-8*n-18<=x<=-8*n-13','-8*n-11<=x<=11 and x mod 2=1','12<=x<=17','x=19','x=20'],
   (920,1763),(0,21))

def literal(n, ticks, expected, expected_q='F'):
 marks={-4*n-2,-4*n+1};q='C';h=0
 for _ in range(ticks):
  op=OP[2*('ABCDEFG'.index(q))+int(h in marks)]
  (marks.add if op[0]=='1' else marks.discard)(h)
  h+=1 if op[1]=='R' else -1;q=op[2]
 actual={h-len(expected)+j for j,v in enumerate(expected) if v=='1'}
 assert q==expected_q and actual==marks, (n,ticks,q)
 return h

if __name__=='__main__':
 main()
 U,V,K='01','11','011'
 for n in range(1,7):
  t=24*n*n+940*n+1776
  literal(n,t,V*3+U*(4*n+12)+V*3+K)
 assert literal(1,38244,V*5+U*120+V+K)==238
 assert literal(1,133043,V+U*9+V*240+V+K)==481
 print('Independent literal runs: six source words and the rank-120 entry verified.')
