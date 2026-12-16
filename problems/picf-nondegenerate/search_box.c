// enumerate (a_1..a_{L-1}) in [-R,R]^(L-1) (zeros allowed, flagged), then all a_L giving m<=MMAX.
// M(a1..a_{L-1}) = [[P,PP],[Q,QQ]];  A = [[P*x+PP, P],[Q*x+QQ, Q]],  v=P, need 2P | P*x+PP-Q, P | Q*x+QQ.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll; typedef __int128 LL;
int L,R,MMAX; char *nd,*dg;
static int issq(ll m){ll s=(ll)sqrtl((long double)m);while(s*s>m)s--;while((s+1)*(s+1)<=m)s++;return s*s==m;}
static void fin(ll P,ll PP,ll Q,ll QQ,int zero){
  if(P==0)return; if((PP-Q)%P)return;
  // b = (x + (PP-Q)/P)/2 ; m = (Q*x+QQ)/P + b^2 ; with x = 2b - e, e=(PP-Q)/P
  ll e=(PP-Q)/P; // m = b^2 + (2bQ - eQ + QQ)/P
  double c=(double)Q/(double)P; ll b0=(ll)floor(-c); ll w=(ll)sqrt((double)MMAX + c*c + fabs((double)(QQ-e*Q)/(double)P))+2;
  for(ll b=b0-w;b<=b0+w;b++){ LL num=(LL)2*b*Q-(LL)e*Q+QQ; if(num%P)continue; LL m=(LL)b*b+num/P;
    if(m<2||m>MMAX)continue; if(issq((ll)m))continue; ll x=2*b-e; if(zero||x==0)dg[(int)m]=1; else nd[(int)m]=1; }
}
void rec(int k,ll p,ll pp,ll q,ll qq,int zero){
  if(k==L-1){fin(p,pp,q,qq,zero);return;}
  for(int x=-R;x<=R;x++){
    LL np=(LL)p*x+pp, nq=(LL)q*x+qq; if(np>4000000000000000000LL||np<-4000000000000000000LL||nq>4000000000000000000LL||nq<-4000000000000000000LL)continue;
    rec(k+1,(ll)np,p,(ll)nq,q,zero||x==0);}
}
int main(int c,char**v){L=atoi(v[1]);R=atoi(v[2]);MMAX=atoi(v[3]);nd=calloc(MMAX+1,1);dg=calloc(MMAX+1,1);
  rec(0,1,0,0,1,0);
  for(int m=2;m<=MMAX;m++) if(nd[m]||dg[m]) printf("%d %d %d\n",m,nd[m],dg[m]); return 0;}
