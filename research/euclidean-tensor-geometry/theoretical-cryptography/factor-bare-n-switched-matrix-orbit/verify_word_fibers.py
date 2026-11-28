"""Compare exact finite layers with all words and their pair counts."""
from itertools import product
from collections import defaultdict
from math import comb

V=(3,2,-2,0,1)

def next_state(letter,v):
    x,y,z,u,w=v
    if letter==0:
        return x+y,x,z+2*u,u,w
    return 2*x+y,x+y,z,u+w,w

# A word is written in chronological action order.
frontier={(0,V)}
fibers=state_count=naive_count=0
for m in range(13):
    exhaustive=set()
    counter=defaultdict(set)
    for word in product((0,1),repeat=m):
        state=V
        for letter in word:
            state=next_state(letter,state)
        a=word.count(0)
        b=m-a
        order=sum(x==1 and y==0 for i,x in enumerate(word) for y in word[i+1:])
        # Independent formula: F^(a+2b) and lower coordinates (-2+2*order,b,1).
        x,y=V[:2]
        for _ in range(a+2*b):
            x,y=x+y,x
        assert state==(x,y,-2+2*order,b,1)
        exhaustive.add((a,state))
        counter[a].add(order)
        naive_count+=1
    assert exhaustive==frontier
    for a, orders in counter.items():
        assert orders==set(range(a*(m-a)+1))
        fibers+=1
        state_count+=len(orders)
    frontier={(a+(letter==0),next_state(letter,v))
              for a,v in frontier for letter in (0,1)}

# The relative-contraction-only counterexample retains every binary numeral.
exp_fibers=exp_max=0
for m in range(13):
    values=defaultdict(set)
    for w in product((0,1),repeat=m):
        numeral=0
        for x in w:
            numeral=2*numeral+x
        values[sum(w)].add(numeral+3**m)
    for k, seen in values.items():
        assert len(seen)==comb(m,k)
        exp_fibers+=1
        exp_max=max(exp_max,len(seen))

print("PASS: Heisenberg words =",naive_count,"count fibers =",fibers,"distinct states =",state_count)
print("PASS: binary-growth boundary fibers =",exp_fibers,"maximum fixed-count states =",exp_max)
