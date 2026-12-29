// g++ -std=c++17 -O2 -Wall -Wextra -pedantic independent.cpp -o /tmp/outer-check
// Run in this folder. This checker expands each promised pattern by permutations.
#include <algorithm>
#include <array>
#include <bitset>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Row = bitset<256>;
using Matrix = array<Row, 256>;

void require(bool b) {
    if (!b) throw runtime_error("certificate rejected");
}
int size_of(int mask) { return int(Row(mask).count()); }
int bit(int i) { return 1 << i; }

struct Type {
    int left = 0, right = 0;
    vector<int> codes;
    Matrix any{}, first{}, middle{}, last{}, tri_left{}, tri_right{};
};

// Produce a single abstract pattern with marked colors 1 on the left and 2 on
// the right. Try every permutation, including the position of the root color.
void expand(Type& t, int code, int k) {
    int overlap = code / 10, flags = code % 10;
    require(flags < 4 && overlap > 0);
    vector<int> category{3};
    bool edge = t.left == 1;
    if (!edge) {
        category.push_back(1 | (flags & 1 ? 2 : 0));
        category.push_back(2 | (flags & 2 ? 1 : 0));
    }
    auto add = [&](int mode, int need) {
        int extra = need-int(count(category.begin(), category.end(), mode));
        require(extra >= 0);
        category.insert(category.end(), extra, mode);
    };
    add(3, overlap);
    add(1, t.left-overlap);
    add(2, t.right-overlap);
    require(int(category.size()) <= k);
    vector<int> color(k);
    iota(color.begin(), color.end(), 0);
    do {
        int l = 0, r = 0;
        for (size_t i = 0; i < category.size(); ++i) {
            if (category[i]&1) l |= bit(color[i]);
            if (category[i]&2) r |= bit(color[i]);
        }
        int c = color[0];
        bool ok = edge || (color[1] >= 3 && color[2] >= 3);
        t.any[l].set(r);
        if (c == 1 && !(l & 1)) {
            t.first[l].set(r);
            if (ok) t.tri_left[l].set(r);
        }
        if (c == 2) {
            t.middle[l].set(r);
            if (ok && !(r & 1)) t.tri_right[l].set(r);
        }
        if (c == 3 && !(r & 1)) t.last[l].set(r);
    } while (next_permutation(color.begin(), color.end()));
}

// Replace the first palette of a relation by a forbidden set of colors.
Matrix avoid(Matrix a, int k) {
    for (int i = 0; i < k; ++i)
        for (int j = 0; j < bit(k); ++j)
            if (j & bit(i)) a[j] |= a[j ^ bit(i)];
    reverse(a.begin(), a.begin()+bit(k));
    return a;
}

Matrix compose(const Matrix& a, const Matrix& b, int k) {
    Matrix c{};
    for (int i = 0; i < bit(k); ++i) if (a[i].any())
        for (int j = 0; j < bit(k); ++j) if (a[i][j]) c[i] |= b[j];
    return c;
}

void closed(const vector<Type>& types, int u, int v, const Matrix& m, int k, bool triangle) {
    bitset<100> found;
    for (int i = 0; i < bit(k); ++i) if (m[i].any())
        for (int j = 0; j < bit(k); ++j) if (m[i][j]) {
            require(!(i&1) && !(j&1) && size_of(i)==u-1 && size_of(j)==v-1);
            int f = triangle ? int(bool(bit(1)&j))+2*int(bool(bit(2)&i)) : 0;
            found.set(10*(1+size_of(i&j))+f);
        }
    require(found.any());
    if (max(u,v)==k) return;
    for (const Type& t : types) if (t.left==u && t.right==v) {
        for (int code : t.codes) require(found[triangle ? code : code-code%10]);
        return;
    }
    require(false);
}

void check(int k) {
    vector<Type> types;
    ifstream file("profiles.txt");
    string line;
    while (getline(file, line)) {
        istringstream s(line);
        int n, c;
        Type t;
        require(bool(s >> n >> t.left >> t.right));
        if (n!=k) continue;
        while (s >> c) {
            t.codes.push_back(c);
            expand(t,c,k);
        }
        require(!t.codes.empty());
        types.push_back(t);
    }
    require(int(types.size())==1+(k-2)*(k-2));
    for (int i=1; i<k; ++i) for (int j=1; j<k; ++j) {
        int m=0;
        for (const auto& t:types) if (t.left==i && t.right==j) {
            ++m;
            if (i==1) require(t.codes==vector<int>{10});
        }
        require(m == int((i==1)==(j==1)));
    }
    vector<Matrix> unmarked;
    for (auto& t:types) {
        unmarked.push_back(avoid(t.any,k));
        t.middle=avoid(t.middle,k);
        t.last=avoid(t.last,k);
        t.tri_right=avoid(t.tri_right,k);
    }
    int triangles=0, triples=0;
    for (auto& a : types) for (size_t j=0; j<types.size(); ++j) {
        auto& b=types[j];
        if (a.right+b.left>k) continue;
        closed(types,a.left+1,b.right+1,compose(a.tri_left,b.tri_right,k),k,true);
        ++triangles;
        auto two=compose(a.first,b.middle,k);
        auto chain=compose(a.any,unmarked[j],k);
        for (size_t h=0; h<types.size(); ++h) {
            auto& c=types[h];
            if (b.right+c.left>k) continue;
            closed(types,a.left+1,c.right+1,compose(two,c.last,k),k,false);
            auto open=compose(chain,unmarked[h],k);
            Row want;
            for (int r=0; r<bit(k); ++r) if (size_of(r)==c.right) want.set(r);
            for (int l=0; l<bit(k); ++l)
                if (size_of(l)==a.left) require(open[l]==want);
            ++triples;
        }
    }
    cout << k << " colors, " << triangles << " triangles and " << triples
         << " triples checked both open and closed\n";
}

int main() {
    for (int k : {6,7,8}) check(k);
}
