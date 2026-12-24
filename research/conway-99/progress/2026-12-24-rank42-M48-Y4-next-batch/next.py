# Use the pinned (unmodified) public coarse-batch verifier and the pinned input tree as described in its README.
# BASE PRIOR.py old-prices.json new-598-price.json [W...]. No optimizer.
from pathlib import Path
import sys,json,hashlib
path=Path(sys.argv[1]);params=sys.argv[2:];assert len(params)>=4
s=path.read_text().split('run([int(k)')[0];sfull=path.read_bytes()
assert hashlib.sha256(sfull).hexdigest()=='e5b630c6882f4894f662e1825569a3482547b9f109e74772a9a2555e2a6985bb'
new=json.loads(Path(params[3]).read_text());Wlist=list(map(int,params[4:])) or [510,512,514,598]
sys.argv=['verify']+params[:3];exec(s)
counts.update({510:(31,690,690,134),512:(33,798,798,186),514:(36,918,918,255),598:(112,8616,2671,1684)})
for w in Wlist:
 price2[str(w)]=price2['508'] if w<550 else price2['600']+[new]
run(Wlist)
