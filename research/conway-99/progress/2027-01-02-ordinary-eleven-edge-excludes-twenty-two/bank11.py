from pathlib import Path
from hashlib import sha256
import sys
src=Path('../src/k13/verify.py')
assert sha256(src.read_bytes()).hexdigest()=='e98bb394edb3cf18738208388e5c75e97d764af9905435224468534fcfae9e6c'
p=src.read_text()
i=p.index("  D=run('check11',0")
j=p.index("   A=run('edgegraphs'",i)
k=p.index("   D=run('check11',y",j)
p=p[:i]+"""  Path('r11.data').write_text(''.join(pending[i]+' '+z+'\\n'for i,z in grams))
  for y,g,b,n,s,m in [(1,55703,4016,5786,64,1412)]:
"""+p[j:k]+"""   with open('x1.data','w')as f:
    for l in data.splitlines():
     *B,g=l.split();S=[int(x)for x in B]
     assert len(S)==11 and sum(v.bit_count()==2 for v in S)==1
     print(*(x if x.bit_count()==3 else x|1024 for x in S),g,file=f)
  for a,b in [('r11.data','c109915b819e4b346756e0e1a5d13ccaf616d1c9fb356d960a22e1b555f8c72a'),('x1.data','0242d42ee174d6b400bb810701880612613141d2304c548ce40d38379a299182')]:
    print(a,sha256(Path(a).read_bytes()).hexdigest(),b)
    assert sha256(Path(a).read_bytes()).hexdigest()==b
  print("PASS: 2253+1412 Gram records")
main()
"""
sys.argv=['bank11','--up','../src/p11','--gen','../src/t13','--central','../src/t12']
exec(compile(p,str(src),'exec'),{'__file__':str(src),'__name__':'rebuild'})
