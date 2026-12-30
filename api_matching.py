from matching_helper import pair_dancers_to_one, score_pair

def match_to_one(target, dancers):
    possible_pairs, shared_style_count = pair_dancers_to_one(target, dancers)

    for pair in possible_pairs:
        dancer_i, dancer_j = pair["dancers"]
        pair["score"] = score_pair(dancer_i, dancer_j, pair["style"], shared_style_count)

    ranked_matches = [pair for pair in possible_pairs if pair["score"] != 0]
    ranked_matches.sort(key=lambda pair: pair["score"], reverse=True)

    # one entry per dancer, ordered by their best-scoring style
    rankings = []
    seen = set()
    for pair in ranked_matches:
        if pair["dancers"][0].id == target.id:
            dancer = pair["dancers"][1]
        else:
            dancer = pair["dancers"][0]
        if dancer.id not in seen:
            seen.add(dancer.id)
            rankings.append(dancer)

    return {"rankings": rankings}