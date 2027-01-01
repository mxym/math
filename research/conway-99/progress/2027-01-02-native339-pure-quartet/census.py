"""Use the frozen five-frame census, keeping the new positive-T floor as the cutoff. Arguments are the six pinned census entry points, optionally a final F."""
from pathlib import Path
import hashlib,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here));from stock import cap
if len(sys.argv)>1 and sys.argv[1].endswith('verify.py'):p=Path(sys.argv.pop(1)).resolve()
else:p=(here.parent/'2027-01-02-native339-five-exceptional-pair'/'verify.py').resolve()
s=p.read_bytes();assert hashlib.sha256(s).hexdigest()=='1e8f3054c244c1d93fc694315d183b380c2d881aad1c5c551305e6bc0eb5a198'
s=s.decode()
a='        if Ereq and Q>=2:'
b='start=[707,705,702,700,697,696,694,691,688];limit=[709,707,704,702,700,697,695,693,690]'
assert s.count(a)==s.count(b)==1
s=s.replace(a,'''        if Ereq>cap(Q,gen):continue
        if Ereq and Q==2 and Ereq>3*comb(gen,2):continue
        if Ereq and Q==3 and (not gen or Ereq>max(5+3*comb(gen,2),3*comb(gen+1,2),6*comb(gen,2))):continue
'''+a).replace(b,'start=[709,707,704,702,700,697,695,693,690];limit=[714,712,710,708,705,703,700,698,696]')
tag=" print('Bound',f,n,flush=True)";assert s.count(tag)==1
s=s.replace(tag,tag+"\n assert n==[709,708,705,703,700,698,695,693,690][f]")
exec(compile(s,str(p),'exec'),{'__file__':str(p),'cap':cap})

