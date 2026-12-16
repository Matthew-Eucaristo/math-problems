// reads graph6 cubic graphs on stdin; prints graphs violating Conjecture 4.1 and summary stats
#include <bits/stdc++.h>
using namespace std;
int n; int adj[64][3]; int deg[64]; int col[64]; int ord[64], pos[64]; unsigned long long mask;
int same[64];
void rec(int i,int b){
    if(i==n){ mask|=1ULL<<b; mask|=1ULL<<(n-b); return; }
    int v=ord[i];
    for(int c=0;c<2;c++){
        if(i==0&&c==0) continue;
        int s=0; bool ok=true; int un=0;
        for(int k=0;k<3;k++){int u=adj[v][k]; if(pos[u]<i){ if(col[u]==c){ s++; if(same[u]>=1) ok=false; } } else un++;}
        if(!ok||s>1) continue;
        // neighbours of other colour with all nbrs coloured are fine
        col[v]=c; same[v]=s;
        for(int k=0;k<3;k++){int u=adj[v][k]; if(pos[u]<i&&col[u]==c) same[u]++;}
        rec(i+1,b+c);
        for(int k=0;k<3;k++){int u=adj[v][k]; if(pos[u]<i&&col[u]==c) same[u]--;}
    }
}
// perfect matching by simple augmenting search (bitmask DP-free): recursive on lowest unmatched vertex
bool pmrec(unsigned long long used){
    if(used==(n==64?~0ULL:((1ULL<<n)-1))) return true;
    int v=__builtin_ctzll(~used);
    for(int k=0;k<3;k++){int u=adj[v][k]; if(!(used>>u&1)){ if(pmrec(used|1ULL<<v|1ULL<<u)) return true; }}
    return false;
}
int main(){
    string s; long long cnt=0,viol=0,half=0; map<string,long long> st;
    while(getline(cin,s)){
        if(s.empty()) continue;
        n=s[0]-63; int bit=0; size_t p=1; memset(deg,0,sizeof deg); int x=0,k=0;
        vector<vector<int>> A(n);
        for(int j=1;j<n;j++)for(int i=0;i<j;i++){ if(k==0){x=s[p++]-63;k=6;} k--; if(x>>k&1){A[i].push_back(j);A[j].push_back(i);} }
        bool cubic=true; for(int i=0;i<n;i++){ if(A[i].size()!=3) cubic=false; }
        if(!cubic){ cerr<<"noncubic "<<s<<"\n"; continue; }
        for(int i=0;i<n;i++)for(int j=0;j<3;j++)adj[i][j]=A[i][j];
        // BFS order
        vector<int> q; vector<char> seen(n,0); q.push_back(0); seen[0]=1;
        for(size_t h=0;h<q.size();h++){int v=q[h]; for(int j=0;j<3;j++){int u=adj[v][j]; if(!seen[u]){seen[u]=1;q.push_back(u);}}}
        if((int)q.size()!=n){ cerr<<"disconnected "<<s<<"\n"; continue; }
        for(int i=0;i<n;i++){ord[i]=q[i];pos[q[i]]=i;}
        mask=0; rec(0,0); cnt++;
        int lo=__builtin_ctzll(mask), hi=63-__builtin_clzll(mask);
        bool gap=false, halfmiss=false;
        for(int b=lo;b<=hi;b++) if(!(mask>>b&1)){ if(2*b==n) halfmiss=true; else gap=true; }
        bool pm=true; if(halfmiss) pm=pmrec(0);
        if(halfmiss) half++;
        if(gap || (halfmiss&&pm)){ viol++; printf("%s lo=%d hi=%d mask=%llx gap=%d halfmiss=%d pm=%d\n",s.c_str(),lo,hi,mask,gap,halfmiss,pm); fflush(stdout);}
        char key[64]; sprintf(key,"lo=%d hi=%d half=%d",lo,hi,(int)!halfmiss); st[key]++;
    }
    fprintf(stderr,"graphs=%lld viol=%lld halfmissing=%lld\n",cnt,viol,half);
    for(auto&e:st) fprintf(stderr,"  %s : %lld\n",e.first.c_str(),e.second);
}
