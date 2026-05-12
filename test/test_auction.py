def check_A_to_B(matching, graph_size):
    assert all(0 <= a < graph_size // 2 and graph_size // 2 <= b < graph_size for (a, b) in matching)

def check_valid_matching(matching):
    already = set()
    for (a, b) in matching:
        assert(a not in already and b not in already)
        already.add(a)
        already.add(b)

def check_maximal_matching(matching, edges):
    covered_vertices = {x for edge in matching for x in edge}
    for u, v in edges:
        assert(u in covered_vertices or v in covered_vertices)

def check_non_decreasing(sequence):
    for i in range(1, len(sequence)):
        assert(sequence[i] >= sequence[i-1])

def check_no_frozen_used(matching, frozen):
    for _, v in matching:
        assert(v not in frozen)

def check_subset_matching(subset, superset):
    assert all((u, v) in superset for (u, v) in subset)

def check_deallocation(dealloc_bidders, current_matching):
    current_bidders = {u for (u, _) in current_matching}
    assert all(dealloc_bidder not in current_bidders for dealloc_bidder in dealloc_bidders)

def check_prefix_execution(sequences):
    for i in range(len(sequences) - 1):
        smaller = sequences[i]
        larger = sequences[i+1]
        assert(smaller == larger[:len(smaller)])

def check_prefix_exec_bool(sequences):
    for i in range(len(sequences) - 1):
        smaller = sequences[i]
        larger = sequences[i+1]
        if smaller != larger[:len(smaller)]:
            return False

    return True
