// Read the cut stream from verify.py --emit. C++17, signed 64-bit arithmetic.
// Candidate enumeration uses trial division and direct coefficient searches.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Int = std::int64_t;
using Row = std::array<Int, 5>;
constexpr Int bound = 750168042778LL;

static void require(bool ok) {
    if (!ok) throw std::runtime_error("certificate failed");
}
static bool prime(Int n) {
    for (Int a = 2; a <= n / a; ++a) if (n % a == 0) return false;
    return n >= 2;
}
static bool pair_sum(Int target, Int a, Int b) {
    if (a < b) std::swap(a,b);
    for (Int w = target; w >= 0; w -= a) if (w % b == 0) return true;
    return false;
}
static bool obstruction(Int p, Int q, Int r, Int power) {
    if (pair_sum(r,p,q) || pair_sum(q*q,p,r) || pair_sum(power,q,r))
        return true;
    for (Int w = power/p*q; w >= 0; w -= power)
        if (pair_sum(w,q*q,r)) return true;
    return false;
}

static std::vector<Row> candidates() {
    std::vector<Row> rows;
    // p^6 < bound, so p < 100. For q and r use just the product
    // bound and the necessary r < pq, without the lower bound q^2/p.
    for (Int p = 3; p < 100; ++p) if (prime(p)) {
        for (Int a : {3,4}) {
            Int power = p*p*p*(a == 4 ? p : 1);
            for (Int q = p+1; q <= bound / power / q / q; ++q) if (prime(q)) {
                Int top = std::min(p*q-1, bound/power/q/q);
                for (Int r = q+1; r <= top; ++r) {
                    if (!prime(r) || obstruction(p,q,r,power)) continue;
                    rows.push_back({power*q*q*r,p,q,r,a});
                }
            }
        }
    }
    std::sort(rows.begin(), rows.end());
    return rows;
}

static std::vector<Int> divisors(Int n) {
    std::vector<Int> ds{1};
    for (Int x = 2; n > 1; ++x) {
        if (x > n/x) x = n;
        auto start = ds;
        Int y = 1;
        while (n % x == 0) {
            n /= x;
            y *= x;
            for (auto v : start) ds.push_back(v*y);
        }
    }
    std::sort(ds.begin(), ds.end());
    ds.pop_back();
    ds.erase(ds.begin());
    return ds;
}

static Int down(Int x, Int h) { return x/h*h; }
static Int up(Int x, Int h) { return (x+h-1)/h*h; }

static void replay(Int n, Int k, Int d, Int i, const std::vector<Int>& ds) {
    require(i > 0 && i < k);
    Int step = n/k, x = i*step, H = n/d;
    Int low = down(x,H), high = up(x,H);
    require(low < x && x < high);
    Int l1 = 0, l2 = n, r1 = 0, r2 = n;
    // Include even the multiples of k. Their grids contain all block endpoints.
    for (Int j : ds) if (k <= j && j < d && d % j != 0) {
        Int h = n/j;
        l1 = std::max(l1, up(x-step,h));
        l2 = std::min(l2, down(x,h));
        r1 = std::max(r1, up(x,h));
        r2 = std::min(r2, down(x+step,h));
        require(down(x,h) > low || up(x,h) < high);
    }
    require(l1 <= l2);
    require(l2 > low || r1 <= r2);
}

int main() {
    const auto rows = candidates();
    Int total = 0;
    for (const auto& row : rows) {
        for (Int v : row) {
            Int t;
            require(bool(std::cin >> t) && t == v);
        }
        Int n = row[0];
        auto ds = divisors(n);
        for (Int d : ds) for (Int k : ds) if (k < d && d % k != 0) {
            Int i;
            require(bool(std::cin >> i));
            replay(n,k,d,i,ds);
            ++total;
        }
    }
    std::cin >> std::ws;
    require(std::cin.eof());
    require(prime(37) && prime(131) && prime(863));
    require(50653LL * 17161 * 863 == bound+1);
    require(!obstruction(37,131,863,50653));
    // Check the grid failure by scanning *all* d cells in integer coordinates.
    Int H = (bound+1) / 179339;
    require(H * 179339 == bound+1);
    for (Int x = 0; x < bound+1; x += H) {
        bool empty_grid = false;
        for (Int j : {863,17161,50653}) {
            Int h = (bound+1)/j;
            if (up(x+1,h) >= x+H) empty_grid = true;
        }
        require(empty_grid);
    }
    std::cout << rows.size() << " lengths, " << total << " cuts verified, "
              << "179339 open cells at the next length checked.\n";
}
