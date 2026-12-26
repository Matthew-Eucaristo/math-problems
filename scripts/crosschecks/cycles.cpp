// Independent check for OEIS A403164. Generate ALL 123-avoiders first.
// Add the largest value after any decreasing prefix. Removing it is unique.
// Inspect cycles only on the resulting whole permutation, without pruning.
#include <array>
#include <cassert>
#include <iostream>
using Row = std::array<int, 16>;
long long counts[16][16]{}, all[16]{};

void visit(Row word, int n) {
    ++all[n];
    int seen=0, triples=0;
    bool accepted=true;
    for (int j=0; j<n && accepted; ++j) {
        if (seen & (1<<j)) continue;
        int k=j, size=0;
        do {
            seen |= 1<<k;
            ++size;
            int next=word[k];
            if (next != j && next <= k) accepted=false;
            k=next;
        } while (k != j);
        if (size==3) ++triples;
    }
    if (accepted) ++counts[n][triples];
    if (n==15) return;
    Row next=word;
    for (int j=n; j>0; --j) next[j]=word[j-1];
    for (int p=0; p<=n; ++p) {
        if (p>=2 && word[p-2]<word[p-1]) break;
        if (p) next[p-1]=word[p-1];
        next[p]=n;
        visit(next,n+1);
    }
}

int main() {
    visit({},0);
    long long catalan=1;
    for(int n=0;n<=15;++n) {
        assert(all[n]==catalan);
        for(int k=3;k<16;++k) assert(counts[n][k]==0);
        std::cout<<n<<" "<<all[n]<<" "<<counts[n][0]<<" "<<counts[n][1]<<" "<<counts[n][2]<<"\n";
        catalan=catalan*(4*n+2)/(n+2);
    }
}
