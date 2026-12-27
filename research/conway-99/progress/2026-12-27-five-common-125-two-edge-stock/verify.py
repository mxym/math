"""Exact six-tip shell for four true 125s; no solver or file input."""
from itertools import permutations, product, combinations
def canon(t):
    blocks={}
    out=[]
    for v in t:
        b=v//2
        if b not in blocks: blocks[b]=(len(blocks),v%2)
        i,j=blocks[b]
        out.append(2*i+(j^(v%2)))
    return tuple(out)
def masks(x):
    a,b=[i for i in range(3) if i!=x//2]
    return [(1<<(2*a+i))|(1<<(2*b+j)) for i,j in product(range(2),repeat=2)]
def same_ok(a,idx):
    return all((a[i]&a[j]).bit_count() <= (idx[i]//2!=idx[j]//2)
               for i,j in combinations(range(len(idx)),2))
def count(n):
    forms=sorted({canon(x) for x in permutations(range(6),n)})
    pairs=list(combinations(range(n),2))
    count=[0,0,0]
    for X in forms:
      if list(X)!=sorted(X):continue
      for Y in forms:
        for d in product(*(masks(x) for x in X)): # y_i's neighbors in u pool
          if not same_ok(d,Y):continue
          candidates=[]
          for i in range(n):
            candidates.append([v for v in masks(Y[i]) if all(
              (v>>Y[j])%2==(d[j]>>X[i])%2 for j in range(n))])
          for c in product(*candidates): # x_i's neighbors in v pool
            if not same_ok(c,X):continue
            count[0]+=1
            P=[(1<<x)|((1<<y)<<6) for x,y in zip(X,Y)]
            N=[((1<<(x^1))|dd)|(((1<<(y^1))|cc)<<6)
               for x,y,dd,cc in zip(X,Y,d,c)]
            cuts=[((P[i]&N[j]).bit_count(),(P[j]&N[i]).bit_count(),
                   (N[i]&N[j]).bit_count()) for i,j in pairs]
            if any(a>1 or b>1 for a,b,m in cuts):continue
            count[1]+=1
            if any(a+b and m>1+a+b for a,b,m in cuts):continue
            count[2]+=1
    return tuple(count)
if __name__=='__main__':
    assert count(3)==(512,163,75)
    assert count(4)==(988,42,0)
    print('PASS 3-source positive controls: 512 -> 163 -> 75; 4-source: 988 -> 42 -> 0')
