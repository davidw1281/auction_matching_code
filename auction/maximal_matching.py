def maximal_matching(edges, node_count):
    matched = [False] * node_count
    matching = []

    for u, v in edges:
        if not matched[u] and not matched[v]:
            matching.append((u, v))
            matched[u] = True
            matched[v] = True

    return matching