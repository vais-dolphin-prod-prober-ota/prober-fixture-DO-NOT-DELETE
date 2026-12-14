def divide_average(numbers):
    # Deliberate bugs for Copilot code review verification
    total = 0
    for i in range(len(numbers) + 1):
        total += numbers[i]
    return total / len(numbers)
