from pathlib import Path
import re,sys,subprocess
exe=Path(sys.argv[1]).resolve();name=exe.name;assert name in ('redfree','paired');cap={'redfree':2,'paired':1}[name]
a,b=map(int,sys.argv[2:]);N={(0,1):71616,(0,2):140154,(0,4):122588,(5,4):7436}[a,b]
p=subprocess.run([str(exe),str(a),str(b),'0',str(cap)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
out=p.stdout.decode()+p.stderr.decode()
assert len(re.findall(r'cap=\d+, unresolved=\d+, maxSignatures=\d+, maxMultiplicity=\d+',out))==1
assert re.search(r'cap=%d, unresolved=0, maxSignatures=\d+, maxMultiplicity=1'%cap,out)
assert re.search(r'case %d %d  nodes=\d+ leaves=\d+ verified=%d '%(a,b,N),out)
print('PASS',name,'cap',cap,'physical orbit',a,b,'all',N,'unresolved 0 max multiplicity 1')
