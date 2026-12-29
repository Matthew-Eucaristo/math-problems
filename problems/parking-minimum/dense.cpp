// Independent enumeration of every permutation. C++17, standard library.
// compile with -O3, optionally -mpopcnt on supporting x86 platforms.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
#include <stdexcept>
#include <vector>

namespace {
using Count = std::uint32_t;
using Rank = std::uint64_t;
constexpr unsigned max_n = 13;
using Rows = std::array<std::vector<Count>,max_n+1>;
Rows prev_rows, rows;
std::array<Rank,max_n+1> fact;
std::array<unsigned,1U<<max_n> bits;
std::array<unsigned,max_n> prefix;
std::array<std::array<Rank,max_n>,max_n+1> replacement;
unsigned n, top, best;
std::vector<std::string> winners;
Rank seen,total;

void visit(unsigned k, unsigned unused, Rank rank, Rank smaller, Count sum) {
    // sum counts the k ways of reopening a prefix spot.
    // If n has not appeared, the direct arrival outside the prefix also works.
    const unsigned lastbit = 1U << (n-1);
    bool outside = unused & lastbit;
    Count value = sum + (outside ? prev_rows[k][smaller] : 0);
    if (n<top) rows[k][rank] = value;
    if (!unused) {
        ++seen;
        total += value;
        if (value <= best) {
            if (value < best) {best = value; winners.clear();}
            std::string w;
            for (unsigned j=0;j<n;++j)
                w += "123456789ABCD"[prefix[j]];
            winners.push_back(w);
        }
        return;
    }
    auto& now = replacement[k];
    auto& next = replacement[k+1];
    const Rank radix = n-1-k;
    for (unsigned m=unused; m; m &= m-1) {
        unsigned piece = m & -m;
        unsigned x = bits[piece-1], before = bits[unused & (piece-1)];
        prefix[k] = x;
        Rank r = outside ? smaller : now[x];
        if (!outside || piece == lastbit) {
            // Remove the hole in the smaller alphabet by substituting y
            // for n. Appending x has one fewer smaller option if y < x.
            for (unsigned left=unused ^ piece; left; left &= left-1) {
                unsigned bit = left & -left;
                unsigned y = bits[bit-1];
                next[y] = outside ? smaller*radix + bits[unused & (bit-1)]
                                  : now[y]*radix + before - (y<x);
            }
        }
        visit(k+1, unused ^ piece, rank*(n-k)+before, smaller*radix+before,
              sum+prev_rows[k][r]);
    }
}
}

int main(int argc, char** argv) {
    top = argc>1 ? std::stoul(argv[1]) : 11;
    if (top < 1 || top > max_n) throw std::runtime_error("Use a length from 1 to 13");
    fact[0]=1;
    for (unsigned i=1;i<=top;++i) fact[i] = i*fact[i-1];
    for (unsigned i=1;i<(1U<<top);++i) bits[i] = bits[i/2]+(i%2);
    prev_rows[0]={1};
    for (n=1;n<=top;++n) {
        if (n<top) for (unsigned k=0;k<=n;++k)
            rows[k].resize(fact[n]/fact[n-k]);
        seen=total=0;
        best=~0U;
        winners.clear();
        visit(0,(1U<<n)-1,0,0,0);
        Rank expected=1;
        for (unsigned i=0;i<n;++i) expected*=n;
        if (seen != fact[n] || total != expected)
            throw std::runtime_error("Wrong totals for outcomes or preference lists");
        std::cout << n << "  " << best;
        for (const auto& w:winners) std::cout << "  " << w;
        std::cout << "  outcomes " << seen << "  lists " << total << std::endl;
        prev_rows.swap(rows);
    }
}
