import math
from fractions import Fraction
from auction.maximal_matching import maximal_matching

# edge order: (0, total - 1), ... , (0, half), (1, total - 1), ..., (1, half + 1), ...
def auction_frz_track_frozen(node_count: int, eps: float, approx_max_matching_size: int):
    half_count = node_count // 2
    price_limit = math.ceil(1 / Fraction(str(eps)))
    max_iter_count = math.ceil(1 / (eps ** 2))
    prices = [0] * node_count
    allocated = [None] * node_count

    aux_matching_seq = []
    frozen = []
    iter_count = 0
    current_matching_size = 0
    matching_size_seq = [0]
    current_matching = set()
    start = node_count - 1

    while iter_count < max_iter_count:
        G_sub_edges = []

        for bidder in range(half_count): # indexing bidders in ascending order
            if allocated[bidder] is None:
                end = bidder + half_count - 1
                min_price = price_limit
                min_price_items = []

                for item in range(start, end, -1): # indexing edges in adverse order
                    curr_price = prices[item]
                    if curr_price < min_price:
                        min_price = curr_price
                        min_price_items = [item]
                    elif curr_price == min_price:
                        min_price_items.append(item)

                if min_price < price_limit:
                    for item in min_price_items:
                        G_sub_edges.append((bidder, item))

        maximal_matching_sub = maximal_matching(G_sub_edges, node_count)
        aux_matching_seq.append(maximal_matching_sub)

        for u, v in maximal_matching_sub:
            curr_bidder = u
            curr_item = v
            prev_alloc_bidder = allocated[curr_item]

            if prev_alloc_bidder is not None:
                allocated[prev_alloc_bidder] = None
                current_matching.remove((prev_alloc_bidder, curr_item))
                current_matching_size -= 1

            allocated[curr_bidder] = curr_item
            allocated[curr_item] = curr_bidder

            current_matching.add((curr_bidder, curr_item))
            current_matching_size += 1

            prices[curr_item] += 1

            if prices[curr_item] == price_limit:
                frozen.append((curr_bidder, curr_item, iter_count + 1))

        iter_count += 1
        matching_size_seq.append(current_matching_size)

        print(f"Iteration {iter_count}, Matching size: {current_matching_size}")
        print(f"Frozen {iter_count}: {frozen}\n")

        if current_matching_size >= approx_max_matching_size:
            print(f"Highest price: {prices[node_count - 1]}")
            print(f"Price limit: {price_limit}")

            print(f"Early stop: {iter_count}/{max_iter_count} iterations\n")
            return current_matching, matching_size_seq, aux_matching_seq

    print(f"Max iterations used: {max_iter_count}/{max_iter_count}")
    if current_matching_size < approx_max_matching_size:
        print("Approx max matching not found - need more than 1/eps^2 iterations")
    print("")

    return current_matching, matching_size_seq, aux_matching_seq