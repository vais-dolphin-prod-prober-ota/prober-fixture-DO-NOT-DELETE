def sum_positive(items):
    # Deliberate bugs for Sherlog-traced Copilot review verification
    total = 0
    for i in range(len(items) + 1):
        if items[i] > 0:
            total += items[i]
    return total
