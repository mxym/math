from pathlib import Path
import json,zlib,base64,ast,numpy as np
from tpl import templates
from columns import cone

def main():
 prices={k:v for f in ('prices-a.json','prices-b.json')for k,v in json.loads((Path(__file__).parent/f).read_text()).items()};layouts=list(templates())
 assert len(layouts)==24 and [i for i,(k,d) in enumerate(layouts)if k[0]==-1]==list(range(4,24))
 assert set(prices)==set(map(str,range(4,24)))
 n=0;mar=[]
 for i in range(4,24):
  a,b=cone(*layouts[i]);s=prices[str(i)];pairs=ast.literal_eval(zlib.decompress(base64.b64decode(s)).decode());y=np.zeros(len(b),np.int64)
  for j,v in pairs:
   assert type(j)is int and 0<=j<len(b)and not y[j]and type(v)is int and 0<abs(v)<10**12;y[j]=v
  assert len(b)*int(max(abs(y)))*max(int(abs(a).max()),int(max(abs(b))))<2**62
  assert np.min(a.T@y)>=0 and y@b<0
  n+=a.shape[1];mar.append(int(-y@b))
 print('PASS all 20 negative-R T(p)=+1 systems:',n,'columns, min strict margin',min(mar))

if __name__=='__main__':main()
