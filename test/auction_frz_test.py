import math

from fractions import Fraction
from auction.maximal_matching import maximal_matching
from test.test_auction import check_A_to_B, check_maximal_matching, check_valid_matching, check_non_decreasing, check_no_frozen_used, check_subset_matching, check_deallocation

# edge order: (0, total - 1), ... , (0, half), (1, total - 1), ..., (1, half + 1), ...
def auction_frz_test(node_count: int, eps: float, approx_max_matching_size: int):
    half_count = node_count // 2
    price_limit = math.ceil(1 / Fraction(str(eps)))
    max_iter_count = math.ceil(1 / (eps ** 2))
    prices = [0] * node_count
    allocated = [None] * node_count

    frozen = set()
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

        # TESTING (maximal_matching_sub)
        check_A_to_B(maximal_matching_sub, node_count)
        check_valid_matching(maximal_matching_sub)
        check_maximal_matching(maximal_matching_sub, G_sub_edges)
        check_no_frozen_used(maximal_matching_sub, frozen)

        usurped_bidders = []
        for u, v in maximal_matching_sub:
            curr_bidder = u
            curr_item = v
            prev_alloc_bidder = allocated[curr_item]

            if prev_alloc_bidder is not None:
                allocated[prev_alloc_bidder] = None
                usurped_bidders.append(prev_alloc_bidder)
                current_matching.remove((prev_alloc_bidder, curr_item))
                current_matching_size -= 1

            allocated[curr_bidder] = curr_item
            allocated[curr_item] = curr_bidder

            current_matching.add((curr_bidder, curr_item))
            current_matching_size += 1

            prices[curr_item] += 1

            if prices[curr_item] == price_limit:
                frozen.add(curr_item)

        # TESTING (current_matching)
        check_A_to_B(current_matching, node_count)
        check_valid_matching(current_matching)
        check_subset_matching(maximal_matching_sub, current_matching)
        check_deallocation(usurped_bidders, current_matching)

        iter_count += 1
        matching_size_seq.append(current_matching_size)

        print(f"Iteration {iter_count}, Matching size: {current_matching_size}")

        if current_matching_size >= approx_max_matching_size:
            return current_matching, matching_size_seq

    print(f"Max iterations used: {max_iter_count}/{max_iter_count}")
    if current_matching_size < approx_max_matching_size:
        print("Approx max matching not found - need more than 1/eps^2 iterations")

    return current_matching, matching_size_seq


def main():
    eps = 0.01
    GRAPH_SIZE = 8000
    max_matching_size = GRAPH_SIZE // 2
    approx_max_matching_size = math.ceil((1 - eps) * max_matching_size)

    print("LOGIC TESTS --------------------------------------------------------------------")
    current_matching, matching_size_seq = auction_frz_test(GRAPH_SIZE, eps, approx_max_matching_size)
    print("LOGIC TESTS PASSED--------------------------------------------------------------\n")

    print("OUTPUT TESTS --------------------------------------------------------------------")
    check_A_to_B(current_matching, GRAPH_SIZE)
    check_valid_matching(current_matching)
    check_non_decreasing(matching_size_seq)
    print("OUTPUT TESTS PASSED-------------------------------------------------------------\n")

    print("ALL TESTS PASSED")

if __name__ == "__main__":
    main()