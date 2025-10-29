file = open("dyp.txt", "w")
file.write("Hello, DYPians.\n")
file.write("This is line 2.\n")
file.close()

file = open("dyp.txt", "a")
file.write("Thank you (appended).\n")
file.write("Welcome (appended).\n")
file.close()

file = open("dyp.txt", "r")
print("File Content:\n")
for line in file:
    print(line.strip())
file.close()
