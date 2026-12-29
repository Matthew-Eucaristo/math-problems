// Optional independent replay for all 8 <= r <= 25, without lower polynomials.
// c++ -O3 -std=c++17 profiles.cpp -o profiles && ./profiles
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Nat = std::uint64_t;
constexpr int limit = 25;
constexpr int maxcost = 2*limit+1;
using Poly = std::array<Nat, limit+1>;
struct Term {
    int cost, degree;
    Poly p;
};
Nat choose[maxcost+2][maxcost+2], total[limit+1], target[limit+1];
std::vector<Term> terms;

void visit(int cost, int degree, const Poly& product, std::size_t first, bool triples) {
    // The unspent cost goes to a single power of (1+x).
    for (int r = std::max(8, cost/2); r <= limit; ++r) {
        int spare = 2*r+1-cost;
        Nat v = 0;
        for (int j = std::max(0, r-spare); j <= std::min(degree, r); ++j)
            v += product[j]*choose[spare][r-j];
        if (v < target[r] || (v == target[r]) != (triples && spare == 1))
            throw std::runtime_error("bad minimum or extra tie");
        ++total[r];
    }
    for (std::size_t i = first; i < terms.size(); ++i) {
        const Term& t = terms[i];
        if (cost+t.cost > maxcost) break;
        Poly next{};
        for (int j = 0; j <= degree; ++j)
            for (int b = 0; b <= std::min(t.degree, limit-j); ++b)
                next[j+b] += t.p[b]*product[j];
        visit(cost+t.cost, std::min(limit, degree+t.degree), next, i,
              triples && t.cost == 2);
    }
}

int main() {
    for (int n = 0; n <= maxcost+1; ++n) {
        choose[n][0] = choose[n][n] = 1;
        for (int j = 1; j < n; ++j)
            choose[n][j] = choose[n-1][j-1]+choose[n-1][j];
    }
    Nat power = 1;
    for (int r = 1; r <= limit; ++r) {
        target[r] = (r+3)*power;
        power *= 3;
    }
    for (int m = 3; m <= maxcost+1; ++m) {
        // Threshold one is all linear factors. Even m with h=m/2
        // splits exactly as one linear factor and the preceding odd majority.
        for (int h = 2; h <= (m+1)/2; ++h) {
            if (2*h == m) continue;
            Term term{m-1, std::min(limit, m-h), {}};
            // Count directly by the presence or absence of the marked point.
            for (int j = 0; j <= term.degree; ++j)
                term.p[j] = choose[m-1][j] + ((j > 0 && j < h) ? choose[m-1][j-1] : 0);
            terms.push_back(term);
        }
    }
    // At total cost w each product has coefficient sum 2^w <= 2^51
    // before truncation, so every partial product fits in Nat.
    visit(0, 0, Poly{1}, 0, true);
    for (int r = 8; r <= limit; ++r)
        std::cout << r << "  " << total[r] << " profiles  " << target[r] << " omissions\n";
}
