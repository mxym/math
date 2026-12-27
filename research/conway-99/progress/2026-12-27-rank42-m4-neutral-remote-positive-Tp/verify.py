from pathlib import Path
import json,zlib,base64,ast,numpy as np
from tpl import templates
from columns import cone
from reflected import cone as refined

def main():
 prices=json.loads((Path(__file__).parent/'prices.json').read_text());layouts=list(templates())
 assert len(layouts)==24 and [i for i,(k,d)in enumerate(layouts)if k[0]==0]==list(range(4))
 forms=((9,10),(5,9),(5,10),(6,9),(6,10));keys=set();nn=0;mar=[]
 for i in range(4):
  for aa in forms:
   for z in ((-1,0)if (i,aa)==(0,(9,10))else(None,)):
    k0=aa if z is None else (*aa,z);key=','.join(map(str,(i,*k0)));keys.add(key);A,b=(cone if z is None else refined)(*layouts[i],k0)
    pairs=ast.literal_eval(zlib.decompress(base64.b64decode(prices[key])).decode());y=np.zeros(len(b),np.int64)
    for j,v in pairs:
     assert type(j)is int and 0<=j<len(b) and not y[j] and type(v)is int and 0<abs(v)<10**12;y[j]=v
    assert len(b)*int(max(abs(y)))*max(int(abs(A).max()),int(max(abs(b))))<2**62
    assert np.min(A.T@y)>=0 and y@b<0
    nn+=A.shape[1];mar.append(int(-y@b))
 assert keys==set(prices)and len(keys)==21
 print('PASS all four neutral R positive-T roots; 19 direct plus 2 reflected systems,',nn,'columns (incl 12 surplus columns), min margin',min(mar))
if __name__=='__main__':main()
