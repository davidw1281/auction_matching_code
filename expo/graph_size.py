import math
import pandas as pd

from auction.auction_accl import auction_accl
from auction.auction_nf import auction_nf


def main():
    GRAPH_SIZES = [20]
    EPSILONS = [0.1]
    FULL_NAMES = {"NF": "No Freezing", "ACCL": "Accelerated"}
    results = {algo_name: {graph_size: [] for graph_size in GRAPH_SIZES} for algo_name in FULL_NAMES}  

    for graph_size in GRAPH_SIZES:
        print(f"Graph size: {graph_size}")
        max_matching_size = graph_size // 2
        print(f"Max matching size: {max_matching_size}")
        approx_max_matching_sizes = [math.ceil((1 - eps) * max_matching_size) for eps in EPSILONS]

        print(f"Algorithm: {FULL_NAMES["NF"]}")
        for _, matching_size_seq, _ in auction_nf(graph_size, EPSILONS, approx_max_matching_sizes):
            iter_count = len(matching_size_seq) - 1
            results["NF"][graph_size].append(iter_count)

        print(f"Algorithm: {FULL_NAMES["ACCL"]}")
        for _, matching_size_seq, _ in auction_accl(graph_size, EPSILONS, approx_max_matching_sizes):
            iter_count = len(matching_size_seq) - 1
            results["ACCL"][graph_size].append(iter_count)


    for algo_name in FULL_NAMES:
        algo_results = pd.DataFrame(results[algo_name], index=EPSILONS)
        print(f"{algo_name} Variant")
        print(algo_results)
        print()


if __name__ == "__main__":
    main()