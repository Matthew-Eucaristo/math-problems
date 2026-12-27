// Read the cut stream from survey.py. C++17, signed 64-bit arithmetic.
// Candidate enumeration uses trial division and direct coefficient searches.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <stdexcept>
#include <vector>

using Int = std::int64_t;
using Row = std::array<Int, 5>;
constexpr Int bound = 100000000000000LL;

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
    // p^6 < bound, so p < 216. For q and r use just the product
    // bound and the necessary r < pq, without the lower bound q^2/p.
    for (Int p = 3; p < 216; ++p) if (prime(p)) {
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

static void replay(Int n, Int k, Int d, Int i, Int skip, const std::vector<Int>& ds) {
    require(i > 0 && i < k);
    Int step = n/k, x = i*step, H = n/d;
    Int low = down(x,H), high = up(x,H);
    require(low < x && x < high);
    Int l1 = 0, l2 = n, r1 = 0, r2 = n;
    // Include even the multiples of k. Their grids contain all block endpoints.
    for (Int j : ds) if (j != skip && k <= j && j < d && d % j != 0) {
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

// Each exceptional line is either a block witness or a weighted
// obstruction to this construction. The latter leaves a profile open.
static bool special(const Row& row, std::istringstream& line, Int d) {
    Int n = row[0], q = row[2], r = row[3], P = n/r/q/q;
    Int H = n/d, dummy;
    require(r < q*q && q*q < d && P < d);
    std::array<Int,3> keys{r, q*q, P};
    char tag;
    require(bool(line >> dummy >> tag) && dummy == d);
    if (tag == 'W') {
        Int u;
        std::array<Int,3> w;
        require(bool(line >> u >> w[0] >> w[1] >> w[2]));
        require(0 < u && u < 10000);
        Int target = 0;
        for (int i = 0; i < 3; ++i) {
            require(0 < w[i] && w[i] < 10000);
            target += w[i]*keys[i];
        }
        require(target < u*(d+1));
        // Test the smallest length B in each demand interval.
        for (Int B = 1; B <= n; B += H) {
            Int sum = 0;
            for (int i = 0; i < 3; ++i) {
                Int h = n/keys[i];
                sum += w[i]*(up(B,h)/h);
            }
            require(sum >= u*(up(B,H)/H));
        }
        return false;
    }
    require(tag == 'B');
    Int used = 0, need = 0;
    std::array<Int,3> fees{};
    while ((line >> std::ws) && !line.eof()) {
        Int t;
        require(bool(line >> t) && 0 <= t && t < d);
        Int b = t*H+1;
        used += b;
        require(used <= n);
        need += up(b,H)/H;
        for (int i = 0; i < 3; ++i) {
            Int h = n/keys[i];
            fees[i] += up(b,h)/h;
        }
    }
    require(need == d+1);
    for (int i = 0; i < 3; ++i) require(fees[i] <= keys[i]);
    return true;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::ifstream file("blocks.txt");
    require(file.good());
    std::string line;
    Int next = 0;
    std::istringstream data;
    auto advance = [&](){
        if (!std::getline(file,line)) { require(file.eof()); next = 0; return; }
        data.clear();
        data.str(line);
        require(bool(data >> next) && next > 0);
    };
    advance();
    const auto rows = candidates();
    Int total = 0, blocks = 0, unresolved = 0;
    for (const auto& row : rows) {
        for (Int v : row) {
            Int t;
            require(bool(std::cin >> t) && t == v);
        }
        Int n = row[0], r = row[3], q = row[2], p = row[1];
        Int D = n/p/q/r, P = n/q/q/r;
        bool split = next == n;
        if (split) {
            if (special(row,data,D)) ++blocks;
            else {
                std::cout << "Remaining profile at " << n << ", d = " << D << '\n';
                ++unresolved;
            }
            data >> std::ws;
            require(data.eof());
            advance();
        }
        auto ds = divisors(n);
        for (Int d : ds) for (Int k : ds) if (k < d && d % k != 0) {
            auto check = [&](Int skip) {
                Int i;
                require(bool(std::cin >> i));
                replay(n,k,d,i,skip,ds);
                ++total;
            };
            if (split && k == r && d == D) { check(q*q); check(P); }
            else check(0);
        }
    }
    std::cin >> std::ws;
    require(std::cin.eof() && !next);
    require(rows.size() == 105023 && blocks == 40 && unresolved == 2);
    std::cout << rows.size() << " lengths, " << total << " cuts, "
              << blocks << " block witnesses, " << unresolved << " method limits.\n";
}
