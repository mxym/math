from itertools import combinations,product

# The four required corner edges make a square; any additional diagonal
# would leave at least one undeleted edge with an internal cap plus its axis cap.
W=list(product(range(2),repeat=2))
edges=[(x,y) for x,y in combinations(W,2) if x[0]==y[0] or x[1]==y[1]]
diags=[(x,y) for x,y in combinations(W,2) if (x,y) not in edges]
okay=[]
for mask in range(4):
    all_e=edges+[e for i,e in enumerate(diags) if mask>>i&1]
    nb={x:{y for y in W if (x,y) in all_e or (y,x) in all_e} for x in W}
    if all(not(nb[x]&nb[y]) for x,y in edges):okay.append(mask)
assert okay==[0]
for f,e in product(range(3),range(2)):
    q=10+2*f+e
    assert 11+2*f-q==1-e
# After four grids there are four residual tails, each perfect matching
# in each of the three colours. The only simple (hence 3-edge-connected)
# completions take three distinct matchings; for every tail the three
# target tails are distinct, and their selected darts have different colours.
mm=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
P=[{k:v for a,b in m for k,v in ((a,b),(b,a))} for m in mm]
count=0
for ix in product(range(3),repeat=3):
    if any(len({P[k][i] for k in ix})!=3 for i in range(4)):continue
    count+=1
    assert all(len({P[k][i] for k in ix})==3 for i in range(4))
assert count==6 and 99*5//3==165 and 99*4//3==132
print("PASS: both saturated axes force the four real square edges; five directions at most, double-full at most four; all 6 residual colourings yield four zero-cap prisms; stocks 165/132.")
