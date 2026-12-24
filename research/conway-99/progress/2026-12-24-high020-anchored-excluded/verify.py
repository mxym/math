from itertools import combinations as C,permutations as perm,product
from collections import Counter
from functools import cache
R=[(i,j)for i,j in C(range(14),2)if i//2!=j//2]
pair=lambda i,j:14+R.index(tuple(sorted((i,j))))
Q=(0,2,4,6);M=(1,3,5,7);T=(8,9,10,11,12,13);root=98
K=lambda x:tuple(pair(i,j)for i,j in C(x,2))
DP=set(Q+K(M));DN=set(M+K(Q))
def I(m):
 while m:
  v=m&-m;yield v.bit_length()-1;m-=v
def cmask(x):return sum(1<<k for k in x)

mat=(53,77,83,106,154,166,169,212)
# Ancillary reference 016 pattern: original construction X[i,j] is bit j of masks at index i.
def options(A,B):
 # A(plus or minus) contains root; B is opposite and the four B adjacent to root are known.
 A=tuple(sorted(A));B=tuple(sorted(B));near=[z for z in B if z<14]
 first=[i for i in range(8)if (mat[0]>>i)&1];second=[i for i in range(8)if not (mat[0]>>i)&1]
 opts=set();av=tuple(sorted(A))
 for cols in perm(near):
  im=dict(zip(first,cols))
  # Signatures to the four near B points assign all seven A sites.
  sig=[tuple(sorted(im[j]for j in first if(mat[i]>>j)&1))for i in range(8)]
  labs={tuple(near) if a==98 else tuple(sorted(set(R[a-14])&set(near))):a for a in A}
  if len(labs)!=8 or any(z not in labs for z in sig):continue
  aa=tuple(labs[z]for z in sig)
  for tail in perm(sorted(set(B)-set(near))):
   mp={**im,**dict(zip(second,tail))}
   ed=tuple(sorted((min(a,mp[j]),max(a,mp[j]))for i,a in enumerate(aa)for j in range(8)if mat[i]>>j&1 and a>=14 and a!=98 and mp[j]>=14))
   opts.add(ed)
 return tuple(sorted(opts))
def transform(s,perm0):
 m=[0]*14
 for i,j in enumerate(perm0):
  m[2*i]=2*j;m[2*i+1]=2*j+1
 for i in range(8,14):m[i]=i
 def cv(x):
  if x==98:return x
  if x<14:return m[x]
  return pair(m[R[x-14][0]],m[R[x-14][1]])
 return tuple(tuple(sorted(cv(x)for x in s0))for s0 in s)
def families():
 U=tuple(sorted((pair(8,10),pair(9,12),pair(11,13)))) # one B3 orbit: union of two perfect matchings is a single alternant 6-cycle.
 A=set();raw=0
 for mi in C(M,2):
  for qi in C(Q,2):
   for pp in perm(qi):
    if any(i//2==j//2 for i,j in zip(mi,pp)):continue
    jp=tuple(pair(i,j)for i,j in zip(mi,pp))
    fp=({98}|(set(K(M))-{pair(*mi)})|set(jp));fn=set(M)|{pair(*qi)}|set(U)
    gn={98}|(set(K(Q))-{pair(*qi)})|set(jp);gp=set(Q)|{pair(*mi)}|set(U)
    assert len(fp)==len(fn)==len(gp)==len(gn)==8
    raw+=1
    k=min(transform((fp,fn,gp,gn),x)for x in perm(range(4)));A.add(k)
 return raw,sorted(A)
raw,shapes=families();print('anchored020 rule, raw active choices and covering S4 orbits',raw,len(shapes),flush=True)
def compact(V,fs):
 ix={v:i for i,v in enumerate(V)};return tuple(cmask(ix[k] for k in s)for s in fs)
def glues(fields):
 fp,fn,gp,gn=map(set,fields);f=frozenset(fp|fn);g=frozenset(gp|gn)
 V=tuple(range(14))+(98,)+tuple(sorted((f|g)-set(range(14))-{98}));n=len(V);ix={k:i for i,k in enumerate(V)}
 sh=compact(V,(fp,fn,gp,gn,DP,DN));pd,nd=sh[-2:]
 base=[]
 for v in V:
  if v==98:base.append(16383)
  elif v<14:base.append((1<<(v^1))|(1<<14)|cmask(ix[h]for h in V[15:]if v in R[h-14]))
  else:base.append(cmask(R[v-14]))
 common=(f&g)-{98};commonpairs=set(C(sorted(common),2));opts=[]
 for i,(F,G)in enumerate([(fp,fn),(gn,gp)]):
  out=[]
  for field in options(F,G):
   v=[0]*n;code=tuple(z for z in field if z in commonpairs)
   for a,b in field:
    j,k=ix[a],ix[b];v[j]|=1<<k;v[k]|=1<<j
   E=[a|b for a,b in zip(v,base)]
   if any((E[i]&E[j]).bit_count()>2-(E[i]>>j&1)for i,j in C(range(n),2)):continue
   out.append((code,v))
  opts.append(out)
 cnt=0;paircnt=0;cases=[];stat=Counter()
 for (k,a),(l,b)in product(*opts):
  if k!=l:continue
  paircnt+=1
  E=[x|y|z for x,y,z in zip(a,b,base)]
  bad=[(V[i],V[j],(E[i]&E[j]).bit_count(),E[i]>>j&1)for i,j in C(range(n),2)if (E[i]&E[j]).bit_count()>2-(E[i]>>j&1)]
  if bad:stat['old codegree']+=1;continue
  raise AssertionError('A joint old C8 graph met every physical codegree bound')
 print('detail joint core failures',sorted(stat.items()),flush=True)
 return [len(o)for o in opts],paircnt,cases
cases={};cc=Counter()
for i,st in enumerate(shapes):
 o,p,g=glues(st);cc['pairs']+=p;cc['raw']+=len(g)
 for w in g:cases[w]=1
 print('anchored020',i,o,p,len(g),flush=True)
assert raw==42 and len(shapes)==3 and cc['pairs']==102 and not cases
print('PASS all 102 joint anchored-020 pairs have an impossible known common neighborhood.')
