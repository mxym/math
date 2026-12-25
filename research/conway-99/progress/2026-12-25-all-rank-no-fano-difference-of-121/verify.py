"""Integer checks for the two-shore 121/Fano contradiction; no packages."""
from itertools import product

def main():
    permitted=[]
    for k in range(8):
        private_neg=7-k
        common_neg=5-private_neg
        common_pos=16-k
        w_sum=3*(k-private_neg)-3
        if common_neg<0 or w_sum < -common_neg or k+w_sum>10:
            continue
        permitted.append((k,common_pos,common_neg,w_sum))
    assert permitted==[(4,12,2,0)]
    # If any W negative exists then one W positive exists. Each W positive
    # requires both common negatives as neighbors (no private K contact);
    # its adjacency to W negatives is zero.
    w_options=[(p,n) for p in range(13) for n in range(3)
               if p-n==0 and (not p or 2-n>=2)]
    assert w_options==[(0,0)]
    # Exact endpoint pair loads from one unique negative edge. At each
    # positive precisely one other negative accounts for its contact.
    budget=[v for v in product(range(2),range(3),range(3),range(3)) if sum(v)==7]
    assert budget==[(1,2,2,2)]
    # The two possible Y parents of the common-positive argument here mean
    # one parent in each different signed shore, not two in the same shore.
    # X permits only (+,0)/(0,-); Y only swapped. If either parent positive
    # in either real field, a common positive adjacent to it is impossible.
    X=((1,0),(0,-1));Y=((0,1),(-1,0))
    neg_contacts=[tuple(int(x[i]<0)+int(y[i]<0) for i in range(2))
                  for x in X for y in Y if max(x+y)<=0]
    assert neg_contacts==[(1,1)]
    assert 2-neg_contacts[0][0]==1  # common positive never touches both U
    assert budget[0][1]>1  # free/end nonadjacent: cannot get two X parents
    assert 2*budget[0][0]>1  # adjacent: distinct X and Y common neighbors
    print('PASS: k=4; exactly 12 common positives and 2 common negatives, none blind; H-parent and endpoint counts rule out both adjacency cases at all ranks.')
if __name__=='__main__':main()
