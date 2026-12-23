# Run with the public (069ee247) boards.py. Only conjugacy of literal graph domains is used.
import sys,runpy
from collections import defaultdict
rows=runpy.run_path(sys.argv[1])['allrecords'];ids={(a,b):i for a,b,k,d,i in rows};p=lambda n:{i for a,b,k,d,i in rows if a==n and abs(k)<=12};assert p(67)==p(359)
assert ids[67,1]==ids[67,3] and ids[67,5]==ids[67,7]
print('PASS #67/1⇔/3, /5⇔/7 and #67⇔359 on all K')