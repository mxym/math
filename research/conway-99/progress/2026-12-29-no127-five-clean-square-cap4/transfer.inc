// Transfer W through an opposite root q into the direction of each of the two reflected 121 pairs.
struct Tvec {B p,n,p2,n2;int norm;};
bool transfers(const B orient[4][2],const B*adjH,const int*namedList,B wp,B wn,B qrow,int opposite,Tvec *ts){
 const B all=one(99)-1,rx=one(opposite);
 for(int k=0;k<2;k++){int h=2*k+!(orient[2*k][1]&rx);B P=orient[h][0],N=orient[h][1];assert(N&rx);
 B pp=wp&N,nn=wn&P,sgp=(wp&~(P|N))|(N&~(wp|wn)),sgn=(wn&~(P|N))|(P&~(wp|wn));
 assert(pp==rx&&!(qrow&rx));B zero=all&~(pp|nn|sgp|sgn);
 B p=(sgp&~qrow)|(zero&qrow),p2=sgp&qrow,n=(sgn&~qrow)|(nn&qrow)|rx,n2=nn&~qrow;
 int norm=pc(p)+pc(n)+4*(pc(p2)+pc(n2));assert(norm==38-2*(pc(wp&P)+pc(wn&N)-pc(wp&N)-pc(wn&P)));
 ts[k]={p,n,p2,n2,norm};
 if(norm&&norm<14||norm==16||norm<=24&&(p2||n2)||norm==26&&!(p2||n2))return false;
 if(p2||n2)continue;
 for(int j=0;j<39;j++){int a=namedList[j];B z=one(a),adj=a==opposite?qrow:adjH[a];int v=int(bool(p&z))-int(bool(n&z)),d=pc(adj&n)-pc(adj&p),t=4*v,s=14-pc(adj);if(abs(d-t)>s)return false;
 if((norm==14||norm==18)&&((p&z)&&(p&adj)||(n&z)&&(n&adj)))return false;
 }
 }
 return true;
}
