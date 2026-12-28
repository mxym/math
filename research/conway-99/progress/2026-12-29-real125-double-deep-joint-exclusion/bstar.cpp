#define main arcm
#include "arc.cpp"
#undef main
int mm[12],wts[60][42],u0[12],vtx[12],nd; long long ct[13],ngd[13],fin;unsigned allsel[12][75][12][3];vector<int>ds[12];U pos[8],neg[8];int needs[60][500][8];int sup[42][9][9],num[42],idg[42][41];U sa[59],sn[59];int bank[400][8];unsigned long long cut2[10];string sf;ofstream outp;int actual[12],totUse[8]={};long long nn=0,trial=0,cap=0;
bool pass(int d,int subset){
 int nsel=__builtin_popcount(subset),budget=nsel*(nsel-1);
 int cum=0,score[42]={};for(int t=subset;t;t&=t-1){int k=__builtin_ctz(t);auto&v=pool[vtx[k]][actual[k]];
 for(int g=0;g<ng;g++)score[g]+=v[g];for(int z=t&(t-1);z;z&=z-1)if(a[vtx[k]]>>vtx[__builtin_ctz(z)]&1)budget--;}
 for(int g=0;g<ng;g++){int s=score[g],m=s/sz[g];cum+=sz[g]*m*(m-1)/2+(s%sz[g])*m;if(cum>budget)return false;}return true;
}
void go(int d){if(cap&&fin>=cap)return;int i=vtx[d];
 for(int k:ds[d]){
 bool gd=true;for(int t=0;t<d;t++)if(!good(i,pool[i][k],vtx[t],pool[vtx[t]][actual[t]])){gd=false;break;}if(!gd)continue;
 ct[d]++;for(int h=0;h<8;h++)if(totUse[h]+needs[i][k][h]>2)gd=false;if(!gd)continue;
 actual[d]=k;for(int w=(1<<d)-1;w;w=(w-1)&((1<<d)-1))if(__builtin_popcount(w)>=2&&!pass(d,w|1<<d)){gd=false;break;}
 if(!gd)continue;ngd[d]++;for(int h=0;h<8;h++)totUse[h]+=needs[i][k][h];
 if(d+1==nd){fin++;if(fin<4){cout<<"witness ";for(int t=0;t<nd;t++)cout<<actual[t]<<" ";cout<<endl;}
  if(outp)for(int t=0;t<nd;t++)outp.put((char)actual[t]);}
 else go(d+1);
 for(int h=0;h<8;h++)totUse[h]-=needs[i][k][h];
 if(cap&&fin>=cap)return;
 }}
int main(int ac,char**av){string s=av[1],pr=av[2];cap=ac>3?atoll(av[3]):0;nd=ac>4?atoi(av[4]):8;int verts[12]={51,52,53,54,55,56,57,58,4,5,6,7};copy(verts,verts+nd,vtx);ifstream h("prop"+s),f(pr+".in"),z(pr+".bin",ios::binary),res(pr+".ac");for(int k=0;k<59;k++)h>>a[k];for(int k=0;k<59;k++)h>>n[k];f>>ng>>nf;for(int g=0;g<ng;g++)f>>sz[g];int v,q,ty,ff[20][42];for(int t=0;t<nf;t++){f>>q>>ty;for(int g=0;g<ng;g++)f>>ff[t][g];}for(int i=0;i<60;i++){f>>v>>v>>group[i];for(int j=0;j<2*ng;j++)f>>v;}
 char c;while(z.get(c)){V x={};z.read((char*)&x,ng);pool[(int)(unsigned char)c].push_back(x);}
 string line;vector<int>D[60];for(int i=0;i<60;i++){getline(res,line);istringstream il(line);while(il>>v)D[i].push_back(v);}
 for(int k=0;k<nd;k++){int i=vtx[k];ds[k]=D[i];for(int z:ds[k])for(int h=0;h<8;h++){int s=ff[h][group[i]],n=0;if(s!=1)for(int g=0;g<ng;g++)if(ff[h][g]==(s==-1?-1:1))n+=pool[i][z][g];needs[i][z][h]=n*(n-1)/2;}}
 if(ac>5)outp.open(av[5],ios::binary);go(0);for(int k=0;k<nd;k++)cout<<ct[k]<<"/"<<ngd[k]<<" ";cout<<"fin "<<fin<<endl;
}
