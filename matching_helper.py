from dancer import Dancer

ACCEPTABLE_ROLE_MATCHES = [{"Leader", "Follower"}, {"Leader", "Switch"}, {"Follower", "Switch"}, {"Switch", "Switch"}]
ATTR_BASE_SCORES = {"level": 100, "want": 100, "mutual_want": 100, "height": 100, "shared_styles": 100}
attr_weights = {"level": 0.8, "height": 0.2}


def pair_dancers_to_many(dancers):
    possible_pairs = []
    shared_style_count = {}

    for i in range(len(dancers)):
        dancer_i = dancers[i]
        other_dancers = dancers[i + 1:]
        possible_pairs_i, shared_style_count_i = pair_dancers_to_one(dancer_i, other_dancers)
        possible_pairs = possible_pairs + (possible_pairs_i)
        shared_style_count |= (shared_style_count_i)

    return possible_pairs, shared_style_count

def pair_dancers_to_one(target, dancers):
    possible_pairs = []
    shared_style_count = {}
    dancer_j = target
    
    for dancer_i in dancers:
        for style_i in dancer_i.styles:
            for style_j in target.styles:
                # Check that styles match
                if style_i == style_j:
                # Check if roles are compatible
                    if {dancer_i.styles[style_i].role, dancer_j.styles[style_j].role} in ACCEPTABLE_ROLE_MATCHES:
                        possible_pairs.append({"dancers": [dancer_i, dancer_j], "style": style_i, "score": 0})
                        if (dancer_i.id, dancer_j.id) not in shared_style_count:
                            shared_style_count[(dancer_i.id, dancer_j.id)] = 1
                        else:
                            shared_style_count[(dancer_i.id, dancer_j.id)] += 1
    return possible_pairs, shared_style_count

def score_pairs(pairs, shared_style_count):
    scored_pairs = {}
    
    for pair in pairs:
        dancer_i, dancer_j = pair["dancers"]
        style = pair["style"]

        score = score_pair(dancer_i, dancer_j, style, shared_style_count)
        scored_pairs[(dancer_i.id, dancer_j.id, style)] = score
        print([dancer_i.id, dancer_j.id], style, score)

    return scored_pairs

def score_pair(dancer_i, dancer_j, style, shared_style_count):
    score = 0

    # score 0 if at least one dancer doesn't want to dance with the other
    if dancer_i.id in dancer_j.excludes or dancer_j.id in dancer_i.excludes:
        return score

    # level match
    level_difference = abs(Dancer.LEVEL_VALS[dancer_i.styles[style].level] - Dancer.LEVEL_VALS[dancer_j.styles[style].level])
    
    if level_difference > 1:
        return score
    
    if level_difference == 0:
        score += 100

    # wants partner bonus
    if dancer_i.id in dancer_j.wants:
        score += ATTR_BASE_SCORES["want"]
    if dancer_j.id in dancer_i.wants:
        score += ATTR_BASE_SCORES["want"]

    # height match
    height_difference = abs(dancer_i.height_in - dancer_j.height_in)
    score += (ATTR_BASE_SCORES["height"] - height_difference)

    # shared styles
    shared_styles = shared_style_count[(dancer_i.id, dancer_j.id)]
    score += shared_styles * ATTR_BASE_SCORES["shared_styles"]

    # normalize
    norm_score = score / (Dancer.MAX_LEVEL_DIFF * ATTR_BASE_SCORES["level"] + ATTR_BASE_SCORES["want"] + ATTR_BASE_SCORES["mutual_want"] + len(Dancer.STYLES) * ATTR_BASE_SCORES["shared_styles"])
    return norm_score
