def Q(n,L):
 q,r=divmod(L,n);return n*q*q+r*(2*q+1)
def gap(p,q,a):
 c=p+q;s=2*c-10;z=10-c;L=40-8*c+a
 assert 18*s-4*(a-L)-c==3*c-20
 return 280-56*c+14*a+2*s*s-(4*(a+Q(z,L))+p*p+q*q+20-3*c)
ans={(p,q):[gap(p,q,a)for a in range(p+q+1)]for p in range(3)for q in range(p,3)}
assert [max(v)for v in ans.values()]==[-180,-130,-66,-64,-24,0]
assert ans[2,2]==[0,-2,-4,-6,-8] and 4+4-6+1>2
assert 20+36-2*14==28
print("PASS: actual 020 shore switch; all 18 four-record inventories and sole impossible same-wing equality.")
