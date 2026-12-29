"""Regression: check both compiled ext headers; a negative residual must be squared as a signed integer."""
from pathlib import Path
import os,subprocess,tempfile
H=Path(__file__).resolve().parent
for nm in ('mainpass.cpp','spill9.cpp','bothS.cpp'):
    s=(H/nm).read_text()
    s=s[:s.index('map<vector<int>,unique_ptr<Frame>>')] + r'''
static_assert(std::is_signed_v<decltype(Ext::S{}.b7)>);
int main(){using llg=long long;
 // Synthetic diagonal-free 39-site chart is not used. Initialize Ext in a dedicated test
 // constructor below that only sets its scale; passes references no graph or exterior catalogue.
 Ext e; e.h2=1; XCol x{};x.b=1; Ext::S a{};a.b7=14;
 // want=0: d=2-r.sum. d=+1 and -1 pass, +2 and -2 fail.
 for(auto t:std::array<std::pair<llg,bool>,4>{{{1,true},{3,true},{0,false},{4,false}}}){
  a.sum=t.first;assert(e.passes(x,a,0)==t.second);
 }
 a.b7=1ll<<61;x.b=a.b7; a.sum=(1ll<<61)+2;assert(!e.passes(x,a,0));
 a.sum=2-(1ll<<61);assert(!e.passes(x,a,0));}
'''
    ext=next(z.split('"')[1] for z in s.splitlines() if z.startswith('#include "e'))
    src=(H/ext).read_text().replace('struct Ext{','struct Ext{Ext()=default;')
    assert 'Ext()=default;' in src
    with tempfile.TemporaryDirectory() as td:
        d=Path(td);(d/ext).write_text(src);(d/'test.cpp').write_text(s)
        subprocess.run([os.getenv('CXX','g++'),'-O1','-std=c++17','-I'+str(H),str(d/'test.cpp'),'-o',str(d/'t')],check=True)
        subprocess.run([str(d/'t')],check=True)
    print(nm,'signed marginal/negative and large residual regressions passed',flush=True)
