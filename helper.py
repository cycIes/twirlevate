from matching_helper import pair_dancers_to_one, score_pair

def match_to_one(target, dancers):
    possible_pairs, shared_style_count = pair_dancers_to_one(target, dancers)
    
    scored_pairs = {}
    dancers_by_id = {dancer.id: dancer for dancer in dancers}
    dancers_by_id[target.id] = target

    for pair in possible_pairs:
        score = score_pair(pair, dancers_by_id, shared_style_count)
        pair["score"] = score
        scored_pairs[(pair["dancers"][0], pair["dancers"][1], pair['style'])] = score
        print(pair)

    def pair_score(pair):
        return pair[1]

    ranked_matches = []
    rankings = []
    
    for pair in scored_pairs.items():
        if pair[1] != 0:
            ranked_matches.append(pair)
    ranked_matches.sort(key=pair_score, reverse=True)

    # one entry per dancer, ordered by their best-scoring style
    seen = set()
    for (dancer_id, _, _), _ in ranked_matches:
        if dancer_id not in seen:
            seen.add(dancer_id)
            rankings.append(dancers_by_id[dancer_id])

    return {"rankings": rankings}