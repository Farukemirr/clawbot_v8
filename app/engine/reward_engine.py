def calculate_reward(quality, reviewer_score):

    score = 0

    score += quality["coverage"] * 1.5
    score += (100 - quality["complexity"] * 2)
    score += quality["lint"] * 4
    score += reviewer_score

    return score
