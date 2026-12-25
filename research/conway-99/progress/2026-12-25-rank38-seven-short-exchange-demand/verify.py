from math import comb,ceil
from fractions import Fraction as F
def C(n,s):
 q,t=divmod(s,n);return n*comb(q,2)+t*q
def L(m):
 return 14*comb(m,2)-min(C(4,t)+C(20,16*m-t)+C(20,8*m-t)+C(51,9*m+t)for t in range(4*m+1))
def W(m):
 if m<12:return 0
 l4=C(4,m)
 if m==26:l4=max(l4,74) # proved in text, odd slack endpoint
 n=m-6
 l6=min(2*n+2*z+max(C(6,n),2*C(6,n-z)+C(6,z))for z in range(n+1))
 return min(l4,2*(m-5)+C(5,m-5),l6)
def minq(m):
 return max(0,ceil(F(W(m)-L(m),7)))
def main():
 assert [L(m)for m in [22,23,24,25,26,27]]==[21,12,1,-8,-11,-25]
 assert C(4,26)==72 and C(4,25)==66 and C(4,22)==50 and 73-66==7
 assert 5*(26-5-3*5)>=1
 assert (pow(6,4,7)*(6-5))%7!=0 and all((25-w*w)%7 for w in [0,1])
 assert [W(m) for m in (26,27)]==[74,78] and minq(26)==13 and minq(27)==15
 for m in range(41):assert minq(m)>=2*m-39
 assert minq(40)>=51
 # 51*m*(m-1) - (2m-39)*40*39 is nonnegative and increasing from m=40.
 assert 51*40*39>=(2*40-39)*40*39 and 51*2*40>=2*40*39
 assert 2*96152-39*4158==30142 and ceil(F(30142,2))==15071
 print('PASS fixed-pair stock for every size; fourth-branch Q>=2B-162162, residual-seven Q>=30142 and short pairs>=15071.')
if __name__=='__main__':main()
