"""Pure integer all-rank check of the necessary five-positive coordinate test."""
from itertools import product, permutations, combinations
from collections import Counter

def templates():
    # Both roots are 0,1. In the path, distinguish the central positive root 0.
    for extra in (0,1):
        yield 'path', (1,1,-1,-1,0), (1,1,-1,0,-1), {(0,2)}|({(3,4)} if extra else set())
    for b,c in product((0,1),repeat=2):
        yield 'square', (1,1,-1,0,0),(1,1,0,-1,-1), ({(2,3)}if b else set())|({(2,4)}if c else set())

def relabel(v,p):
    a=[0]*5
    for i,j in enumerate(p):a[j]=v[i]
    return tuple(a)

def consistent(f,g,j,e,kind):
    hit=[i for i in range(5) if f[i] and g[i]]
    if kind=='mixed': return True # only absolute bound four is used
    if not hit:return True
    if kind=='ordinary' and abs(j)!=4:return True
    if kind=='Fano' and abs(j)==1:return len(hit)==1 and f[hit[0]]*g[hit[0]]==j
    if len(hit)>abs(j) or any(j*f[i]*g[i]<=0 for i in hit):return False
    # Fano absolute 2/4 contacts form an edge/square; ordinary 4 forms a square.
    return all(((i,k) in e)==(f[i]!=f[k]) for i,k in combinations(hit,2))

def main():
    ct=Counter(); cc=Counter()
    for a,F,D,E in templates():
        for b,ft,dt,et in templates():
            for p in permutations(range(5)):
                R=frozenset((0,1));T=frozenset(p[:2])
                if R==T:continue # same mark recovers both fields from the mixed sum
                if E!={tuple(sorted((p[i],p[j]))) for i,j in et}:continue
                f= relabel(ft,p);d=relabel(dt,p)
                ct[a,b]+=1
                row=(4+7*sum(F[i]for i in T),6+7*sum(D[i]for i in T))
                col=(4+7*sum(f[i]for i in R),6+7*sum(d[i]for i in R))
                for B in (-4,-2,-1,1,2,4):
                    C=row[0]-B;H=col[0]-B;J=row[1]-H
                    if C+J!=col[1] or max(abs(C),abs(H))>4 or J not in (-4,-2,-1,0,1,2,4):continue
                    if not consistent(F,f,B,E,'Fano') or not consistent(D,d,J,E,'ordinary'):continue
                    cc[a,b]+=1
    assert sum(ct.values())>0 and not cc
    print("PASS: distinct marked decompositions with matching induced positive graph",dict(sorted(ct.items())),"cross-product completions",sum(cc.values()))
if __name__=='__main__':main()

def check230():
    ct=0
    for e in (set(),{(2,3)}):
        for t in permutations(range(4)):
            if set(t[:2])=={0,1} or {tuple(sorted((t[i],t[j]))) for i,j in e}!=e:continue
            F=(1,1,-1,0);D=(1,1,0,-1);f=[0]*4;d=[0]*4
            for i,j in enumerate(t):f[j]=F[i];d[j]=D[i]
            row=(3+7*sum(F[j]for j in t[:2]),5+7*sum(D[j]for j in t[:2]))
            col=(3+7*sum(f[:2]),5+7*sum(d[:2]));ct+=1
            for B in (-4,-2,-1,1,2,4):
                C=row[0]-B; H=col[0]-B; J=row[1]-H
                if C+J!=col[1] or abs(C)>4 or abs(H)>4 or J not in (-4,-2,-1,0,1,2,4):continue
                # The four positive positions lie in 0..3; pad the 5-site test.
                assert not (consistent(F+(0,),tuple(f)+(0,),B,e,'Fano') and consistent(D+(0,),tuple(d)+(0,),J,e,'ordinary'))
    print('PASS: distinct 230 root-mark relabellings',ct,'cross-product completions 0')
if __name__=='__main__':check230()
