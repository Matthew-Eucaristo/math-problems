// Independent upward search. Input a successor array using digits 1..6.
// Output the numbers of containing permutations at orders 7,8,9,10.
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>

using State = std::uint64_t;
using Layer = std::unordered_set<State>;

// Store the actual labels in slots 1..10. Slot zero is unused.
State set_entry(State s, unsigned i, State value) {
    return (s & ~(State(15) << (4*i))) | (value << (4*i));
}
unsigned read_entry(State s, unsigned i) {
    return (s >> (4*i)) & 15;
}

Layer grow(const Layer& current, unsigned n) {
    Layer next;
    for (State s : current) {
        for (unsigned d = 1; d <= n+1; ++d) {
            State lifted = 0;
            for (unsigned i = 1; i <= n; ++i) {
                unsigned y = read_entry(s,i);
                lifted = set_entry(lifted, i+(i>=d), y+(y>=d));
            }
            next.insert(set_entry(lifted,d,d));
            for (unsigned i = 1; i <= n+1; ++i) if (i != d) {
                State split = set_entry(lifted,d,read_entry(lifted,i));
                next.insert(set_entry(split,i,d));
            }
        }
    }
    return next;
}

int main() {
    std::string p;
    while (std::cin >> p) {
        if (p.size() != 6) return 1;
        State s = 0;
        for (int i = 1; i <= 6; ++i) {
            if (p[i-1] < '1' || p[i-1] > '6') return 2;
            s = set_entry(s,i,p[i-1]-'0');
        }
        Layer layer{s};
        for (unsigned n = 6; n < 10; ++n) {
            layer = grow(layer,n);
            std::cout << layer.size() << (n == 9 ? '\n' : ' ');
        }
    }
}
