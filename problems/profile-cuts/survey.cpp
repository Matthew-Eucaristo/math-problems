// Independent replay, C++17. Write one bit per length, in increasing order.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using I = std::int64_t;
constexpr I limit = 1000000;

struct Ratio {
    I top, bottom;
    bool operator<(Ratio other) const {
        return top * other.bottom < other.top * bottom;
    }
};

// Express the two cut tests on the unit interval. Here a grid with j
// parts has points t/j. All cross products are bounded by limit^2.
bool separates(const std::vector<I>& ds, I k, I d) {
    for (I i = k - 1; i > 0; --i) {
        Ratio lower{0, 1}, upper{1, 1};
        for (I j : ds) {
            if (j < k || d % j == 0) continue;
            // Include multiples of k too. Their bounds are redundant.
            lower = std::max(lower, Ratio{((i-1)*j + k-1)/k, j});
            upper = std::min(upper, Ratio{i*j/k, j});
        }
        if (!(upper < lower) && Ratio{i*d/k, d} < upper) return true;
    }
    return false;
}

bool sums(I x, I a, I b) {
    if (a > b) std::swap(a,b);
    for (I rest = x; rest >= 0; rest -= b)
        if (rest % a == 0) return true;
    return false;
}

bool check(I n, I& tests) {
    // Trial division, independent of the smallest-prime-factor sieve.
    I left = n;
    std::array<I,4> p{}, power{};
    int len = 0;
    for (I f = 2; f*f <= left; ++f) {
        if (left % f) continue;
        p[len] = f;
        power[len] = 1;
        do {
            power[len] *= f;
            left /= f;
        } while (left % f == 0);
        if (++len == 4) return false;
    }
    if (left > 1) {
        p[len] = power[len] = left;
        ++len;
    }
    if (len <= 2) return true;
    if (len == 4) return false;
    for (int j = 0; j < 3; ++j)
        if (sums(power[j], p[(j+1)%3], p[(j+2)%3])) return false;

    std::vector<I> ds;
    for (I t = 2; t*t <= n; ++t) {
        if (n % t) continue;
        ds.push_back(t);
        if (t*t != n) ds.push_back(n/t);
    }
    for (I k : ds) for (I d : ds) {
        if (k >= d || d % k == 0) continue;
        if (!separates(ds,k,d)) {
            std::cerr << "Undecided n=" << n << " k=" << k << " d=" << d << '\n';
            throw std::runtime_error("missing certificate");
        }
        ++tests;
    }
    return true;
}

int main() {
    I tests = 0, yes = 0;
    for (I n = 1; n <= limit; ++n) {
        const bool universal = check(n, tests);
        yes += universal;
        std::cout << (universal ? '1' : '0');
    }
    std::cout << '\n';
    std::cerr << tests << " grid separations, " << yes << " universal, "
              << limit-yes << " obstructed\n";
}
