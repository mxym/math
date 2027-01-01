// A^2 + A = 12I + 2J on the 99-vertex graph. Account for the known
// 15-ball rows and every already assigned negative row. Levels count
// each known edge once, even if both its ends have assigned rows.
struct Counts{U one[98],two[98];};
Counts known[13];
inline int first(U v){return (uint64_t)v?__builtin_ctzll((uint64_t)v):64+__builtin_ctzll((uint64_t)(v>>64));}
void resetcounts(){
 auto&L=known[12];for(int i=0;i<98;i++)L.one[i]=L.two[i]=0;
 for(int i=0;i<98;i++)for(int j=0;j<i;j++){
   int c=0;
   if(i<84)c=pop(label[i]&label[j]);
   else if(j<84)c=pop(label[j]&((1<<(i-84)) | (1<<((i-84)^1))));
   else c=1+((i^1)==j);
   if(c){L.one[i]|=bit(j);L.one[j]|=bit(i);}
   if(c==2){L.two[i]|=bit(j);L.two[j]|=bit(i);}
 }
}
inline bool spend(int p,int a,int left,U raw){
 auto&L=known[p];auto&M=known[p-1];int s=n[a];
 U R=raw&(bit(84)-1),adj=R,X=R|(U(label[s])<<84),P=X,S=bit(s);
 for(int t=0;t<12;t++)if(!(left&(1<<t))&&t!=a)adj&=~bit(n[t]);
 if(adj&L.two[s])return false;
 int selected[14],cnt=0;
 for(;P;P&=P-1){int t=first(P);U T=bit(t),inc=(X^T)|((adj&T)?S:0);
   if(L.two[t]&inc)return false;
   selected[cnt++]=t;
 }
 // Only copy after the choice has passed the caps for every pair.
 M=L;
 M.two[s]|=adj&M.one[s];M.one[s]|=adj;
 for(int j=0;j<cnt;j++){int t=selected[j];U T=bit(t),inc=(X^T)|((adj&T)?S:0);
   M.two[t]|=inc&M.one[t];M.one[t]|=inc;
 }
 return true;
}
