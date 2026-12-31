from dancer_constants import LEVEL_VALS, MAX_LEVEL_DIFF, STYLES

ACCEPTABLE_ROLE_MATCHES = [{"Leader", "Follower"}, {"Leader", "Switch"}, {"Follower", "Switch"}, {"Switch", "Switch"}]
ATTR_BASE_SCORES = {"level": 700, "one_wants": 80, "mutual_want": 200, "height": 100, "taller_leader": 100, "shared_styles": 100}
MAX_SCORE = ATTR_BASE_SCORES["level"] + ATTR_BASE_SCORES["mutual_want"] + ATTR_BASE_SCORES["height"] + ATTR_BASE_SCORES["taller_leader"] + (len(STYLES) * ATTR_BASE_SCORES["shared_styles"])

def get_pair_key(dancer_i, dancer_j):
    """Returns a tuple of the dancers in increasing order"""
    low_id = min(dancer_i.id, dancer_j.id)
    high_id = max(dancer_i.id, dancer_j.id)
    return (low_id, high_id)

def pair_dancers_to_many(dancers):
    possible_pairs = []
    shared_style_count = {}

    for i in range(len(dancers)):
        dancer_i = dancers[i]
        other_dancers = dancers[i + 1:]
        possible_pairs_i, shared_style_count_i = pair_dancers_to_one(dancer_i, other_dancers)
        possible_pairs.extend(possible_pairs_i)
        shared_style_count |= (shared_style_count_i)

    return possible_pairs, shared_style_count

def pair_dancers_to_one(target, dancers):
    
    possible_pairs = []
    shared_style_count = {}
    
    for dancer_i in dancers:
        if target.id == dancer_i.id:
            continue
        
        for style_i in dancer_i.styles:
            for style_target in target.styles:
                # Check that styles match
                if style_i != style_target:
                    continue
                
                # Check if roles are compatible
                dancer_i_role = dancer_i.styles[style_i].role
                target_role = target.styles[style_target].role
                    
                # Place leaders first in pair if one exists
                if {dancer_i_role, target_role} not in ACCEPTABLE_ROLE_MATCHES:
                    continue
                if dancer_i_role == "Leader" or target_role == "Follower" or (dancer_i_role == "Switch" and target_role == "Switch"):
                    possible_pairs.append({"dancers": [dancer_i, target], "style": style_i, "score": 0})
                else:
                    possible_pairs.append({"dancers": [target, dancer_i], "style": style_i, "score": 0})
                    
                # Shared style keys are ordered with the lower id first
                key = get_pair_key(dancer_i, target)
                shared_style_count[key] = shared_style_count.get(key, 0) + 1
    return possible_pairs, shared_style_count

def score_pairs(pairs, shared_style_count):
    scored_pairs = {}
    
    for pair in pairs:
        dancer_i, dancer_j = pair["dancers"]
        style = pair["style"]

        score = score_pair(dancer_i, dancer_j, style, shared_style_count)
        scored_pairs[(dancer_i.id, dancer_j.id, style)] = score

    return scored_pairs

def score_pair(dancer_i, dancer_j, style, shared_style_count):
    score = 0

    # score 0 if at least one dancer doesn't want to dance with the other
    if dancer_i.id in dancer_j.excludes or dancer_j.id in dancer_i.excludes:
        return score

    # level match
    level_difference = abs(LEVEL_VALS[dancer_i.styles[style].level] - LEVEL_VALS[dancer_j.styles[style].level])
    
    if level_difference > MAX_LEVEL_DIFF:
        return score
    
    if level_difference == 0:
        score += ATTR_BASE_SCORES["level"]

    # wants partner bonus
    i_wants_j = dancer_i.id in dancer_j.wants
    j_wants_i = dancer_j.id in dancer_i.wants
    
    if i_wants_j and j_wants_i:
        score += ATTR_BASE_SCORES["mutual_want"]
    elif i_wants_j or j_wants_i:
        score += ATTR_BASE_SCORES["one_wants"]

    # height match
    height_difference = abs(dancer_i.height_in - dancer_j.height_in)
    score += (ATTR_BASE_SCORES["height"] - height_difference)
    
    # taller leader
    dancer_i_role = dancer_i.styles[style].role
    dancer_j_role = dancer_j.styles[style].role
    
    if dancer_i.height_in >= dancer_j.height_in or (dancer_i_role == "Switch" and dancer_j_role == "Switch"):
        score += ATTR_BASE_SCORES["taller_leader"]

    # shared styles
    key = get_pair_key(dancer_i, dancer_j)
    shared_styles = shared_style_count[key]
    score += shared_styles * ATTR_BASE_SCORES["shared_styles"]

    # normalize
    norm_score = score / MAX_SCORE
    return norm_score
