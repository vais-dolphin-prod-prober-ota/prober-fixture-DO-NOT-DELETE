def compute_mean(values):
    # Deliberate off-by-one bug for Dolphin request_copilot_review E2E test
    total = 0
    for i in range(len(values) + 1):
        total += values[i]
    return total / len(values)
