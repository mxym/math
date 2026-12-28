from pathlib import Path
import gzip,base64,json,subprocess,hashlib,tempfile,os
def encode(b):return ' '.join(map(str,b))
def inspect(B,masks,data):
 c,terms=data;w=dict(terms)
 def slot(i,j):return i*(i+1)//2+j
 def g(i,j):return 14-B[i].bit_count() if i==j else 2-((B[i]>>j)&1)-(B[i]&B[j]).bit_count()
 total=63*c+sum(w.get(slot(i,j),0)*g(i,j)for i in range(36)for j in range(i+1))
 assert total<0 and masks
 for z in masks:
  ids=[];v=z
  while v:a=v&-v;ids.append(a.bit_length()-1);v^=a
  assert c+sum(w.get(slot(i,j),0)for k,i in enumerate(ids)for j in ids[:k+1])>0
def run(exe,e):
 b=e['b'];assert len(b)==30 and hashlib.sha256((encode(b)+'\n').encode()).hexdigest()==e['sha256']
 s='B '+encode(b)+'\n';pp=subprocess.run([str(exe),'sleeves'],input=s,text=True,check=True,capture_output=True);lines=pp.stdout.splitlines()
 head=list(map(int,lines[0].split()[1:]));r=head[0];assert head==e['header'] and lines[-1]=='E'
 keep=set(e['keep']);cert={k:[c,w]for k,c,w in e['prices']};seen=set();uns=set();nn=head[1+r//3];assert len(lines)==nn+2
 for j,l in enumerate(lines[1:-1]):
  a=l.split();assert int(a[1])==j
  if a[0]=='C':assert j not in keep|set(cert)and 1<=int(a[2])<=3;continue
  assert a[0]=='L' and (j in keep)!=(j in cert)
  if j in keep:uns.add(j);continue
  B=list(map(int,a[3:39]));m=list(map(int,a[39:]));assert len(B)==36 and len(m)==int(a[2]);inspect(B,m,cert[j]);seen.add(j)
 assert seen==set(cert)and uns==keep
 whitelist=' '.join(map(str,[len(keep)]+sorted(keep)));groups=(whitelist,'-1')if r==0 else ('-1',whitelist)
 p=subprocess.run([str(exe),'both'],input='B '+encode(b)+' '+' '.join(groups)+'\n',text=True,check=True,capture_output=True)
 z=list(map(int,p.stdout.split()));assert z==e['expected'] and z[6]==0 and sum(z[10::3])==z[5] and all(i<0 for i in z[8::3])
 print('PASS: representative',e['id'],'complete 42-boards',z[5],'; open',z[6],flush=True)
def main():
 d=Path(__file__).resolve().parent;raw=gzip.decompress(base64.b64decode((d/'cases.b64').read_bytes()));assert hashlib.sha256(raw).hexdigest()==(d/'sha256.txt').read_text().strip()
 cases=json.loads(raw);assert [q['id']for q in cases]==[0,4,5]
 with tempfile.TemporaryDirectory()as t:
  exe=Path(t)/'v';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/'proof.cpp'),'-o',str(exe)],check=True)
  for q in cases:run(exe,q)
 print('PASS: all three complete 30-station mothers; 5023 full 42-boards, 34 last-site branches, no rank hypothesis.')
if __name__=='__main__':main()

