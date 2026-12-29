from external import go
from boards import heads
ns=[go(*x)for x in heads()]
assert ns==[9450,24864,15714,22337,8898]
print('PASS all',sum(ns),'integer exterior columns across all five physical boards')
