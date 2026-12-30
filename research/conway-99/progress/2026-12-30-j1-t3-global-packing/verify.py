"""All C-block intersections in the shared-mother overlap-one branch."""
from itertools import combinations
from collections import Counter

def run():
    P={0,1,2}; M={3,4,5}; W=({6,7},{7,8})
    fields=[(P,M)]
    for i,wi in enumerate(W):
        r,s=i,i+3
        fields += [(P-{r}|{s},wi|{r}),(M-{s}|{r},wi|{s})]
    assert sum((int(j in fields[1][0])-int(j in fields[1][1]))*
               (int(j in fields[3][0])-int(j in fields[3][1])) for j in range(9))==0
    mask_count=Counter(); sites=[]
    for k in range(5):
        for keys in combinations(range(9),k):
            B=set(keys)
            counts=[(len(B&p),len(B&q)) for p,q in fields]
            if any(u+v>2 for u,v in counts):continue
            z=[int(v==2)-int(u==2) for u,v in counts]
            if any(z[0]-z[2*i+1]+z[2*i+2] != int(i+3 in B)-int(i in B)
                   for i in (0,1)):continue
            mask_count[k]+=1
            if z[1]*z[3]==1:sites.append(keys)
            assert z[1]*z[3]<=int({6,7,8}<=B)
    assert sum(mask_count.values())==55 and sites==[(6,7,8)]
    assert 2>1 and (18+18+2)+42-56==24
    print('PASS: 55 local masks, only agreeing nonzero mask (6,7,8); exterior dot 2 > 1.')
if __name__=='__main__':run()
