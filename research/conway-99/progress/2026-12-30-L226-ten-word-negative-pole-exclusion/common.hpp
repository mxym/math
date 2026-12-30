#include <bits/stdc++.h>
using namespace std;using U=unsigned;U B(int i){return 1u<<i;}int cnt(U m){return __builtin_popcount(m);}int pop(U&m){int i=__builtin_ctz(m);m&=m-1;return i;}
U a[18],pos=0,neg[4],bp[4],leaf=15<<14,corner=15<<10;int c[10],m[10],ic[4],o[4][4],ff[6];int fids[]={3,5,9,6,10,12};int bi=0;long nn=0;
void edge(int i,int j){a[i]|=B(j);a[j]|=B(i);}void del(int i,int j){a[i]^=B(j);a[j]^=B(i);}
int depI(int j){int w=j>=14?-2:j>=10?0:j==0?-3:(pos>>j&1)?1:-1;return (8+4*w+cnt(pos&a[j])-cnt((1022^pos)&a[j])-3*!!(a[j]&1))/2;}
int quota(int i,int h){return 4+4*(int((bp[h]>>i)&1)-int((neg[h]>>i)&1))+cnt(a[i]&bp[h]);}
bool iso(int i,int h){return i<10 && (m[i]>>h&1) && (c[i]<0||c[i]==h);}
