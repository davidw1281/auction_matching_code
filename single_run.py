import math

from auction.auction_accl import auction_accl
from auction.auction_frz import auction_frz
from auction.auction_frz_track_frozen import auction_frz_track_frozen
from auction.auction_nf import auction_nf

def main():
    GRAPH_SIZE = 2000
    eps = 0.02
    max_matching_size = GRAPH_SIZE // 2
    approx_max_matching_size = math.ceil((1 - eps) * max_matching_size)

    auction_frz_track_frozen(GRAPH_SIZE, eps, approx_max_matching_size)
    #auction_frz(GRAPH_SIZE, eps, approx_max_matching_size)
    #next(auction_nf(GRAPH_SIZE, [eps], [approx_max_matching_size]))
    #next(auction_accl(GRAPH_SIZE, [eps], [approx_max_matching_size]))

if __name__ == "__main__":
    main()