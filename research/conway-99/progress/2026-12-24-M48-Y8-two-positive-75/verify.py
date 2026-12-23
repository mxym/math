"""Named two-335 positive-site types, selected M48/Y8 t=0 face."""
import itertools
phases=[(3,10,17,24),(4,11,18),(5,12,19),(1,8,15,22)]
def permitted(m,c,a):
    if c=='same': return m>=7
    if -1 in c and m in (19,22,24): return False
    if c==(0,0) and ((a and m<7) or m==1): return False
    if c==(-1,0) and a and m==1: return False
    if c==(-1,-1) and not a and m==18: return False
    return True
types=[('same',0)]+list(itertools.product(((-1,-1),(-1,0),(0,0)),range(2)))
counts=[]
for ms in phases:
    cases=[(m,c,a) for m in ms for c,a in types]
    k=sum(permitted(m,c,a) for m,c,a in cases)
    counts.append((len(cases),k))
print('NAMED',counts)
assert counts==[(28,22),(21,18),(21,15),(28,20)]
print('EXACT',sum(a for a,b in counts),sum(b for a,b in counts))

