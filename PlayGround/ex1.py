def f(numbers: list[int]):
    print("Count: ", len(numbers))
    print("Sum: ", sum(numbers))
    print("Average: ", sum(numbers) / len(numbers))
    print("Min: ", min(numbers))
    print("Max: ", max(numbers))
    print("Sorted: ", sorted(numbers, reverse=True))

    even = []
    for n in numbers:
        if n % 2 == 0:
            even.append(n)

    print("Even: ", even)


numbers = [12, 5, 8, 21, 3, 16, 7, 10]
f(numbers)