import math
import matplotlib.pyplot as plt

from auction.auction_frz import auction_frz
from auction.auction_nf import auction_nf
from collections import defaultdict
from copy import deepcopy

def main():
    GRAPH_SIZE = 2000
    print(f"Graph size: {GRAPH_SIZE}")
    EPSILONS = [0.1, 0.05, 0.02, 0.01, 0.008, 0.005] 
    ALGORITHMS = {"frz": auction_frz, "nf": auction_nf}
    FULL_NAMES = {"frz": "Freezing", "nf": "No Freezing"}

    max_matching_size = GRAPH_SIZE // 2
    print(f"Max matching size: {max_matching_size}")
    approx_max_matching_sizes = [math.ceil((1 - eps) * max_matching_size) for eps in EPSILONS]
    results = defaultdict(dict)

    print(f"Algorithm: {FULL_NAMES["frz"]}")
    for eps, approx_max_matching_size in zip(EPSILONS, approx_max_matching_sizes):
        print(f"Epsilon: {round(eps, 5)}")
        print(f"Approx max matching size: {approx_max_matching_size}")

        _, matching_size_seq, _ = auction_frz(GRAPH_SIZE, eps, approx_max_matching_size)
        results[eps]["frz"] = deepcopy(matching_size_seq)

    print(f"Algorithm: {FULL_NAMES["nf"]}")
    for eps, (_, matching_size_seq, _) in zip(EPSILONS, auction_nf(GRAPH_SIZE, EPSILONS, approx_max_matching_sizes)):
        results[eps]["nf"] = deepcopy(matching_size_seq)

    for eps, approx_max_matching_size in zip(EPSILONS, approx_max_matching_sizes):
        plt.figure()

        for algo_name in ALGORITHMS:
            y_vals = results[eps][algo_name]
            x_vals = range(len(y_vals))

            plt.plot(x_vals, y_vals, label=FULL_NAMES[algo_name])

        plt.xlabel("Iteration Count")
        plt.ylabel("Matching Size")
        plt.title(f"Matching Size Evolution (ε = {round(eps, 5)}, approx = {approx_max_matching_size})")
        plt.legend()
        plt.grid(True)

    plt.show()


if __name__ == "__main__":
    main()