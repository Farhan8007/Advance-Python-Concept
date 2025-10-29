


n = int(input("Enter a number: "))


if n < 1:
    print("Please enter a natural number .")
else:
    print("Natural numbers up to", n, "are:")
    for i in range(1, n + 1):
        print(i)
