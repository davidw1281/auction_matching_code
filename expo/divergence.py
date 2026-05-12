import math
from auction.auction_frz import auction_frz
from auction.auction_frz_track_frozen import auction_frz_track_frozen
from auction.auction_nf import auction_nf
from itertools import zip_longest

def main():
    GRAPH_SIZE = 70
    max_matching_size = GRAPH_SIZE // 2
    eps = 0.2
    approx_max_matching_size = math.ceil((1 - eps) * max_matching_size)

    
    print("FRZ VERSION -----------------------------------------------------------------------------")
    _, frz_match_size_seq, frz_aux_matching_seq = auction_frz_track_frozen(GRAPH_SIZE, eps, approx_max_matching_size)

    print("NF VERSION -----------------------------------------------------------------------------")
    _, nf_match_size_seq, nf_aux_matching_seq = next(auction_nf(GRAPH_SIZE, [eps], [approx_max_matching_size]))

    
    for i, (a, b) in enumerate(zip_longest(frz_aux_matching_seq, nf_aux_matching_seq), start=1):
        print(f"Aux matching {i}:")
        print(f"FRZ = {a}")
        print(f"NF = {b}")
        print("\n")

    for i, (a, b) in enumerate(zip_longest(frz_match_size_seq[1:], nf_match_size_seq[1:]), start=1):
        print(f"Matching size {i}:")
        print(f"FRZ = {a}")
        print(f"NF = {b}")
        print("\n")
    
    print("\nMATCHING SIZE EQUALITY CHECK ------------------------------------------------------")
    if frz_match_size_seq == nf_match_size_seq:
        print("TRUE - Match size evolutions are equal")
    else:
        print("FALSE - Match size evolutions are not equal")

    print("\nAUXILIARY MATCHING EQUALITY CHECK ------------------------------------------------------")
    if frz_aux_matching_seq == nf_aux_matching_seq:
        print("TRUE - Auxiliary matching sequences are equal")
    else:
        print("FALSE - Auxiliary matching sequences are not equal\n")

    frz_not_new = set()
    nf_not_new = set()
    divergence = divergence_point(frz_aux_matching_seq, nf_aux_matching_seq, frz_not_new, nf_not_new)
    if not divergence: # by default since FRZ is still identical to NF
        print("FRZ has not diverged")
    else:
        print(f"Divergence point = {divergence} iterations\n")
        for i in range(divergence - 1, len(frz_aux_matching_seq)): # frz_seq and nf_seq are same length
            print(f"Iteration {i + 1}")
            # auxiliary matchings N_i
            frz_aux = frz_aux_matching_seq[i]
            nf_aux = nf_aux_matching_seq[i]

            # set versions of auxiliary matchings N_i
            frz_aux_set = set(frz_aux)
            nf_aux_set = set(nf_aux)

            symmetric_edges = 0
            frz_new_edges = 0
            frz_usurper_edges = 0
            nf_new_edges = 0
            nf_usurper_edges = 0

            for bidder, item in frz_aux:
                if (bidder, item) in nf_aux_set:
                    symmetric_edges += 1
                else:
                    if item in frz_not_new:
                        frz_usurper_edges += 1
                    else:
                        frz_new_edges += 1

            for bidder, item in nf_aux:
                if (bidder, item) not in frz_aux_set:
                    if item in nf_not_new:
                        nf_usurper_edges += 1
                    else:
                        nf_new_edges += 1

            for _, item in frz_aux:
                frz_not_new.add(item) # item is no longer new (if it was before this iteration)

            for _, item in nf_aux:
                nf_not_new.add(item) # item is no longer new (if it was before this iteration)

            print(f"Symmetric edges = {symmetric_edges}")
            print(f"FRZ new edges = {frz_new_edges}, NF new edges = {nf_new_edges}")
            print(f"FRZ usurper edges = {frz_usurper_edges}, NF usurper edges = {nf_usurper_edges}\n")
            assert(frz_new_edges == nf_new_edges)        


def divergence_point(frz_aux_matching_seq, nf_aux_matching_seq, frz_not_new, nf_not_new):
    for i, (frz_aux, nf_aux) in enumerate(zip(frz_aux_matching_seq, nf_aux_matching_seq)):
        if frz_aux != nf_aux:
            return i + 1
        
        for _, item in frz_aux:
            frz_not_new.add(item) # item is no longer new (if it was before this iteration)

        for _, item in nf_aux:
            nf_not_new.add(item) # item is no longer new (if it was before this iteration)
        
    return None

if __name__ == "__main__":
    main()