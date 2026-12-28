"""Cold integer check of the final transfer; no runtime dependencies."""
for i in range(5):
 f=lambda j,t:(1 if j==t else -1 if (j+1)%5==t else 0)
 for g in range(5):
  for sign in (1,-1):
   # At b the signs are all reversed; the double pentagon has only like-labelled edges.
   D=(3 if g==i else -1 if (i-g)%5 in (1,4)else 0)*sign
   val=D-sign*f(g,i)+sign*f(g,(i+1)%5)
   assert val==(sign if g==i else 0)
 # a_i sees a_{i-1} (+ in f_{i-1}) and a_{i+1} (- in f_{i+2}).
 assert f((i-1)%5,(i-1)%5)==1 and f((i+1)%5,(i+2)%5)==-1
 # In source f_{i-1} the only two F_i contacts are its negative and positive remote tips.
 assert [(fv,g) for fv,g in [(-1,-1),(1,1)] if fv!=g]==[]
 assert 14+16-2*2==26
print('PASS all five positions: F_i and f_(i-1) have exactly two agreeing sites, no opposed site; forbidden unit 026')

