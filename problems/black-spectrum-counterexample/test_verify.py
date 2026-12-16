import verify as V


def test_graph6_roundtrip_petersen_spectrum():
    n, e = V.parse_graph6("ICOf@pSb?")
    assert n == 10 and V.is_cubic(n, e) and V.is_connected(n, e)
    assert sorted(V.spectrum_backtrack(n, e)) == [4, 6]
    assert sorted(V.spectrum_components(n, e)) == [4, 6]


def test_petersen_explicit():
    assert sorted(V.spectrum_components(10, V.PETERSEN)) == [4, 6]
    assert V.has_perfect_matching(10, V.PETERSEN)
    # Petersen is consistent with the conjecture: only n/2 is missing
    assert not V.refutes_interval_part(10, V.spectrum_backtrack(10, V.PETERSEN))


def test_k4():
    assert sorted(V.spectrum_components(4, V.K4)) == [2]


def test_validity_definition():
    # path on 3 vertices, all black: component of size 3 -> invalid
    assert not V.is_valid_components(3, [(0, 1), (1, 2)], [1, 1, 1])
    assert V.is_valid_components(3, [(0, 1), (1, 2)], [1, 1, 0])


def test_structural_checks():
    assert V.is_cubic(20, V.DODECAHEDRON) and V.is_connected(20, V.DODECAHEDRON)
    assert V.is_cubic(20, V.DESARGUES) and V.is_connected(20, V.DESARGUES)
    assert V.has_perfect_matching(20, V.DODECAHEDRON)
    assert not V.is_cubic(3, [(0, 1), (1, 2)])
    assert not V.is_connected(8, V.K4 + [(a + 4, b + 4) for a, b in V.K4])
    assert not V.has_perfect_matching(3, [(0, 1), (1, 2)])


def test_dodecahedron_backtrack():
    spec = V.spectrum_backtrack(20, V.DODECAHEDRON)
    assert sorted(spec) == [8, 10, 12]
    assert V.refutes_interval_part(20, spec)
    for b, col in spec.items():
        assert sum(col) == b and V.is_valid_components(20, V.DODECAHEDRON, col)


def test_dodecahedron_bruteforce_agrees():
    assert sorted(V.spectrum_components(20, V.DODECAHEDRON)) == [8, 10, 12]


def test_desargues():
    assert sorted(V.spectrum_backtrack(20, V.DESARGUES)) == [8, 10, 12]


def test_lean_witnesses():
    # colourings c8 and c10 used in lean/Dodecahedron.lean
    for black in ([0, 3, 6, 8, 11, 13, 15, 17], [0, 1, 3, 5, 6, 9, 11, 12, 14, 17]):
        col = [int(v in black) for v in range(20)]
        assert V.is_valid_components(20, V.DODECAHEDRON, col)


def test_all_listed_counterexamples():
    lines = open("data/counterexamples_n20.g6").read().split()
    assert len(lines) == 18 and len(set(lines)) == 18
    for s in lines:
        n, e = V.parse_graph6(s)
        assert n == 20 and V.is_cubic(n, e) and V.is_connected(n, e)
        assert sorted(V.spectrum_backtrack(n, e)) == [8, 10, 12]
