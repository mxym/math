def q(n,s):
 a,r=divmod(s,n)
 return (n-r)*a*a+r*(a+1)*(a+1)
def v(k,b):return q(16,2*k)+q(8,-b)+q(64,2*b-8*k)+q(11,6*k-b)
t=[v(5,b)for b in range(10,21)]
print('k5',t)
assert t==[82,80,78,76,74,72,70,70,70,70,72]
assert [b for b in range(10,21)if v(5,b)<=70]==list(range(16,20))
print('k6',min(v(6,b)for b in range(12,25)))
assert min(v(6,b)for b in range(12,25))==98
