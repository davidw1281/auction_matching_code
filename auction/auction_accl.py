import math
from auction.maximal_matching import maximal_matching

# edge order: (0, total - 1), ... , (0, half), (1, total - 1), ..., (1, half + 1), ...
def auction_accl(node_count: int, epsilons: list[float], approx_max_matching_sizes: list[int]):
    half_count = node_count // 2
    prices = [0] * node_count
    allocated = [None] * node_count

    aux_matching_seq = []
    iter_count = 0
    current_matching_size = 0
    matching_size_seq = [0]
    current_matching = set()
    start = node_count - 1

    for eps, approx_max_matching_size in zip(epsilons, approx_max_matching_sizes):
        print(f"Current epsilon: {round(eps, 5)}")
        max_iter_count = math.ceil(1 / (eps ** 2))

        while iter_count < max_iter_count:
            G_sub_edges = []

            for bidder in range(half_count):
                if allocated[bidder] is None:
                    end = bidder + half_count - 1
                    min_price = float('inf')
                    min_price_items = []

                    for item in range(start, end, -1):
                        curr_price = prices[item]

                        if curr_price < min_price:
                            min_price = curr_price
                            min_price_items = [item]
                        elif curr_price == min_price:
                            min_price_items.append(item)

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

                end = curr_bidder + half_count - 1
                next_min_price = float('inf')

                for item in range(start, end, -1):
                    if item != curr_item:
                        curr_price = prices[item]
                        if curr_price < next_min_price:
                            next_min_price = curr_price

                if next_min_price == float('inf'):
                    next_min_price = 0

                if next_min_price > prices[curr_item]:
                    prices[curr_item] = int(next_min_price + 1)
                else:
                    prices[curr_item] += 1

            iter_count += 1
            matching_size_seq.append(current_matching_size)

            print(f"Iteration {iter_count}, Matching size: {current_matching_size}")

            if current_matching_size >= approx_max_matching_size:
                print(f"Early stop: {iter_count}/{max_iter_count} iterations\n")
                yield current_matching, matching_size_seq, aux_matching_seq
                break
        else:
            print(f"Max iterations used: {max_iter_count}/{max_iter_count} iterations")
            if current_matching_size < approx_max_matching_size:
                print("Approx max matching not found - need more than 1/eps^2 iterations")
            print("")
            yield current_matching, matching_size_seq, aux_matching_seq