def classify_batch(weights: list[int]) -> str:
    count = len(weights)
    total = 0
    heavy = 0
    if count == 0:
        return "empty"
    for weight in weights:
        if weight <= 0:
            return "invalid"
        total += weight
        if weight > 5:
            heavy += 1
    if total > 20:
        return "overweight"
    if heavy > 0:
        return "heavy"
    return "standard"
