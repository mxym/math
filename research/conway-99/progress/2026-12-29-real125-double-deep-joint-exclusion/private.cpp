#define main oldmain
#include "physical.cpp"
#undef main
int main(int ac,char**av){string s=av[1],p=av[2];ifstream pr("prop"+s),z(p+".in"),b(p+".bin",ios::binary),sel(av[3],ios::binary),src("board"+s);ofstream all(av[4],ios::binary);int ns=atoi(av[5]),mx=ac>6?atoi(av[6]):0;if(ns<=0||ns>21)return 2;for(int i=0;i<59;i++){U64 y;pr>>y;aa[i]=y;}for(int i=0;i<59;i++){U64 y;pr>>y;nn[i]=y;}for(int r:roots){root|=bit(r);nn[r]|=ALL^(bit(59)-1);}for(int i=59;i<99;i++)nn[i]=root|bit(i);string line;for(int i=0;i<3;i++)getline(src,line);for(int k=0;k<10;k++)for(int i=0;i<59;i++){int h;src>>h;if(h==1)pos[k]|=bit(i);if(h==-1)neg[k]|=bit(i);}z>>ng>>nf;int t;for(int g=0;g<ng;g++)z>>sz[g];for(int k=0;k<nf*(2+ng);k++)z>>t;for(int i=0;i<60;i++){z>>t>>t>>group[i];for(int j=0;j<2*ng;j++)z>>t;}for(int i=60;i<99;i++)group[i]=group[59];for(int i=0;i<99;i++)sets[group[i]]|=bit(i);char c;while(b.get(c)){V x={};b.read((char*)&x,ng);opts[(int)c].push_back(x);}ifstream dd(p+".ac");for(int i=0;i<60;i++){getline(dd,line);istringstream l(line);while(l>>t)Dom[i].push_back(t);}

 string domfile=av[6];ifstream dn(domfile);vector<int> dom[60];for(int i=0;i<60;i++){getline(dn,line);istringstream in(line);int v;while(in>>v)dom[i].push_back(v);}int maxdepth=ac>7?atoi(av[7]):21;char seed[21];
 while(sel.read(seed,ns)){LState g;g.nd=ns;for(int j=0;j<ns;j++)g.choice[j]=(unsigned char)seed[j];if(!g.run(false))continue;
 std::function<void(LState&)> visit=[&](LState&st){int k=st.nd;if(k==maxdepth){for(int j=0;j<k;j++){if(st.choice[j]>255)abort();all.put((char)st.choice[j]);}return;}
 int v=st.anchor(k);for(int q:dom[v]){LState w=st;w.choice[w.nd++]=q;if(w.run(true))visit(w);}};visit(g);}
}