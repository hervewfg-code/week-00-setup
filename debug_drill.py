def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    # Bug: subtracting 1 from len(numbers) causes wrong average (or ZeroDivisionError on 1 item)
    return total / (len(numbers) - 1)


if __name__ == "__main__":
    scores = [80, 90, 100]
    avg = calculate_average(scores)
    print(f"Average score: {avg}")