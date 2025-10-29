n = int(input("Enter a number: "))


if n < 1:
    print("Please enter a natural number greater than 0.")
else:
    print("Odd natural numbers up to", n, "are:")
    i = 1
    while i <= n:
        print(i)
        i += 2
