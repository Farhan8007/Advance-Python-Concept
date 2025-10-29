n = int(input("Enter the number of rows: "))

i = 1
while i <= n:
    j = 0
    while j < i:
        print(chr(65 + j), end='')  # 65 is ASCII for 'A'
        j += 1
    print()
    i += 1