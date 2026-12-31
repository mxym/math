#include "fn6two.hpp"
int main(int ac,char**av){ifstream f("fn6roles.bin",ios::binary),kf("fn6roles.bin.keys",ios::binary);Card rec;map<int,vector<Card>>dd;while(f.read((char*)&rec,sizeof(rec)))dd[rec.z].push_back(rec);
 ofstream out(av[1],ios::binary);long long count=0,cap[3]{};int zz=0;while(kf.read((char*)g.data(),80)){vector<Card>D;set<array<u,13>>seen;for(auto&t:dd[zz]){array<u,13>k;k[0]=t.mark;copy(t.out,t.out+6,k.begin()+1);copy(t.inside,t.inside+6,k.begin()+7);if(seen.insert(k).second)D.push_back(t);}
 for(int i=0;i<(int)D.size();i++)for(int j=0;j<i;j++)if(roles(D[i],D[j])){Merge m(D[i],D[j]);if(!m.ok())continue;vector<ul>L;m.outs=&L;m.dfs(0);
 for(ul bits:L){u a[37]{};a[0]=zz;a[1]=D[i].id;a[2]=D[j].id;a[3]=D[i].mark;a[4]=D[j].mark;copy(m.GG.begin(),m.GG.end(),a+5);for(int r=0;r<6;r++){u q=(bits>>(6*r))&63;a[25+r]|=q<<26;for(int s=0;s<6;s++)if((q>>s)&1)a[31+s]|=1u<<(20+r);}out.write((char*)a,sizeof(a));cap[pc(a[3]&a[4]&1023)]++;count++;}}
 zz++;}cerr<<zz<<" "<<count<<" ("<<cap[1]<<","<<cap[2]<<")\n";}
