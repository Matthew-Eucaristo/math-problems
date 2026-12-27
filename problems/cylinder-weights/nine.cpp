#include "transfer.hpp"

// On a walk of charge zero every edge is tight. Compress eighteen
// successive tight steps to one unweighted relation between column cuts.
template<class Visit>
void successors(int r, Id j, const Costs& cost, Visit visit) {
    auto& a=layers[r];
    auto& next=cost[(r+1)%period];
    const Id x=a.offsets[j], end=a.offsets[j+1] & ~start;
    int charge=((x & start) ? 3 : 0) - (r==17 ? 7 : 0);
    for (Id k=x & ~start; k<end; ++k) {
        Id dest=a.edges[k];
        assert(cost[r][j] <= charge+next.at(dest));
        if (cost[r][j] == charge+next[dest]) visit(dest);
    }
}

void closedWalks(const Costs& cost) {
    std::vector<Id> active;
    for (Id i=0; i<cost[0].size(); ++i) active.push_back(i);
    std::size_t largest=0;
    for (auto& values:cost) largest=std::max(largest, values.size());
    std::vector<unsigned char> seen(largest);
    auto step = [&](std::vector<Id>& from,int r) {
        std::vector<Id> to;
        for (Id i:from) successors(r,i,cost,[&](Id j) {
            if (!seen[j]) { seen[j]=1; to.push_back(j); }
        });
        for (Id j:to) seen[j]=0;
        from.swap(to);
    };
    // Repeated images of the whole set decrease. No closed walk can
    // lose a vertex, regardless of the number of rounds.
    for (int round=0; round<100; ++round) {
        auto size=active.size();
        for (int r=0; r<period; ++r) step(active,r);
        if (size==active.size()) break;
    }
    constexpr Id n=22602;
    assert(active.size()==n);
    std::vector<Id> names(cost[0].size(),n);
    for (Id i=0; i<n; ++i) names[active[i]]=i;
    std::vector<std::vector<Id>> edges(n);
    std::size_t count=0;
    for (Id i=0; i<n; ++i) {
        std::vector<Id> next{active[i]};
        for (int r=0; r<period; ++r) step(next,r);
        for (Id dest:next) {
            assert(names[dest]<n);
            edges[i].push_back(names[dest]);
        }
        count+=next.size();
    }
    std::cout << n << " surviving cuts, " << count << " ordered pairs" << std::endl;
    assert(count==81351);

    // Reachability over Boolean matrices, including repeated vertices.
    std::vector<std::bitset<n>> reach(n), following(n);
    for (Id i=0; i<n; ++i) reach[i].set(i);
    for (int m=1; m<=15; ++m) {
        Id returns=0;
        for (Id i=0; i<n; ++i) {
            following[i].reset();
            for (Id j:edges[i]) following[i] |= reach[j];
            returns+=following[i][i];
        }
        if (m%3==0) std::cout << "Length " << m << ", returning cuts " << returns << std::endl;
        assert(returns==(m==9 ? 1476 : m==12 ? 1176 : 0));
        reach.swap(following);
    }
}

// Solve potential[u] <= 3*new - 7*wrap + potential[v] on every edge u -> v.
// All potentials start at zero. After relaxation inspect each inequality
// again, without modifying any value.
void certificate() {
    Costs cost;
    for (int r=0; r<period; ++r) cost[r].resize(layers[r].offsets.size()-1);
    for (int pass=0; pass<=100; ++pass) {
        bool changed=false;
        for (int r=period-1; r>=0; --r) {
            auto& a=layers[r];
            auto& next=cost[(r+1)%period];
            for (Id j=0; j<cost[r].size(); ++j) {
                const Id x=a.offsets[j], end=a.offsets[j+1] & ~start;
                int best=0;
                for (Id k=x & ~start; k<end; ++k)
                    best=std::min(best,next[a.edges[k]]);
                int cap=best + ((x & start) ? 3 : 0) - (r==17 ? 7 : 0);
                if (cost[r][j]>cap) {
                    cost[r][j]=cap;
                    changed=true;
                }
            }
        }
        if (!changed) break;
    }
    for (int r=0; r<period; ++r) {
        auto& a=layers[r];
        auto& next=cost[(r+1)%period];
        for (Id j=0; j<cost[r].size(); ++j) {
            const Id x=a.offsets[j], end=a.offsets[j+1] & ~start;
            int charge=((x & start) ? 3 : 0) - (r==17 ? 7 : 0);
            for (Id k=x & ~start; k<end; ++k)
                assert(cost[r][j] <= charge+next.at(a.edges[k]));
        }
    }
    closedWalks(cost);
    std::cout << "Every edge passed. Closed walks satisfy 3k >= 7m." << std::endl;
}

int main() {
    build();
    certificate();
}
