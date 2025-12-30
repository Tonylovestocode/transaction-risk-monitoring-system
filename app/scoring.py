RULE_WEIGHTS = {
    "HIGH_AMOUNT": 50,
    "VELOCITY_SPIKE": 30
}

def calculate_score(triggered_rules):
    score = sum(RULE_WEIGHTS.get(rule, 0) for rule in triggered_rules)
    return min(score, 100)

def decision_from_score(score):
    if score >= 70:
        return "FLAG"
    elif score >= 40:
        return "REVIEW"
    return "APPROVE"
