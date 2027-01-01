from pathlib import Path as P
import subprocess as sp,sys,tempfile
src=P(__file__).resolve().parent
with tempfile.TemporaryDirectory() as t:
 for e,expect in [(1,{6:280,7:1246,8:60480,9:967932,10:1699670,11:623392,12:107870,13:22204,16:896,21:8}),(3,{9:6552,10:22652,11:75152,12:25488,13:36400,14:16472,15:15120,16:7616,20:4032,25:50})]:
  d=P(t);exe=d/'maximal'
  if not (d/'quartic').exists():sp.run(['c++','-std=c++17','-O3',str(src/'quartic.cpp'),'-o',str(d/'quartic')],check=True)
  if not exe.exists():sp.run(['c++','-std=c++17','-O3',str(src/'maximal.cpp'),'-o',str(exe)],check=True)
  with (d/f'all{e}.raw').open('w')as out:
   s=sp.run([str(exe),str(e),'12'],stdout=out,stderr=sp.PIPE,text=True,check=True).stderr
  ns,nodes=s.split('nodes ');ns=dict(tuple(map(int,z.split(':')))for z in ns.split())
  assert ns==expect and int(nodes)=={1:7550549,3:709921}[e]
  print('all cliques',e,ns,'nodes',int(nodes),flush=True)
  sp.run([sys.executable,'-IB',str(src/'exact.py'),str(e),t],check=True)
print('PASS: heavy-free ordinary family size <=51 if station rank >=40')
