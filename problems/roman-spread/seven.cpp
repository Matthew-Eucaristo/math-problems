// Exhaust all labeled graphs on seven vertices. Use all vertex permutations
// to identify the classes, then test every subset of the missing edges.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <iostream>
#include <set>
using namespace std;

using Graph = array<int, 7>;
constexpr unsigned endMask = 1u << 21;
Graph makeGraph(unsigned code) {
    Graph g{};
    for (int a=0; a<7; ++a) {
        g[a] |= 1 << a;
        for (int b=a+1; b<7; ++b,code>>=1) {
            if (!(code&1)) continue;
            g[a] |= 1<<b;
            g[b] |= 1<<a;
        }
    }
    return g;
}

unsigned permute(const Graph& g, const array<int,7>& p) {
    unsigned code=0, bit=1;
    for (int i=0; i<7; ++i) {
        for (int j=i+1; j<7; ++j,bit<<=1) {
            if (g[p[i]] & (1<<p[j])) code |= bit;
        }
    }
    return code;
}

int main() {
    array<int,7> p{0,1,2,3,4,5,6};
    set<unsigned> classes;
    for (unsigned code=0; code<endMask; ++code) {
        auto g = makeGraph(code);
        int reach=1;
        for (int j=0; j<7; ++j)
            for (int i=0; i<7; ++i)
                if (reach & (1<<i)) reach |= g[i];
        if (reach!=127) continue;
        if (popcount(unsigned(g[0]))!=4) continue;
        // Keep all graphs with degrees in weakly decreasing order.
        if (!is_sorted(g.begin(),g.end(),[](unsigned a,unsigned b) {
            return popcount(a)>popcount(b);
        })) continue;
        unsigned best=code;
        do {
            bool okay=true;
            for (int i=0; i<7; ++i)
                if (popcount(unsigned(g[i]))!=popcount(unsigned(g[p[i]]))) okay=false;
            if (okay) best=min(best,permute(g,p));
        } while (next_permutation(p.begin(),p.end()));
        classes.insert(best);
    }
    assert(classes.size()==62);
    set<unsigned> five;
    int winners=0;
    for (unsigned code : classes) {
        const unsigned missing=endMask-1-code;
        auto price = [&](unsigned extra) {
            auto g=makeGraph(code|extra);
            int ans=7;
            for (unsigned twos=0; twos<128; ++twos) {
                int cost=2*popcount(twos);
                if (cost>=ans) continue;
                unsigned zeros=0;
                for (unsigned t=twos;t;t&=t-1) zeros|=g[countr_zero(t)];
                ans=min(ans,cost+7-popcount(zeros));
            }
            return ans;
        };
        int initial=price(0),small=22,large=0;
        for (unsigned f=missing; f; f=(f-1)&missing) {
            if (price(f)>=initial) continue;
            bool minimal=true;
            for (unsigned t=f;t;t&=t-1) {
                if (price(f^(t&-t))<initial) {
                    minimal=false;
                    break;
                }
            }
            if (minimal) {
                small=min(small,popcount(f));
                large=max(large,popcount(f));
            }
        }
        assert(small<=large && large-small<=2);
        int minDegree=popcount(unsigned(makeGraph(code)[6]))-1;
        if (initial==4) assert((minDegree==1)==(large-small==2));
        if (large-small==2) {
            ++winners;
            if (initial==5) five.insert(code);
        }
    }
    assert(winners==29 && five==set<unsigned>({2417,4774,7708}));
    cout << "62 classes, 29 extremizers, 3 of weight five.\n";
}
