file = open("myfile.txt", "w")
line1 = input("Enter first line to write: ")
line2 = input("Enter second line to write: ")
file.write(line1 + "\n")
file.write(line2 + "\n")
file.close()

file = open("myfile.txt", "a")
line3 = input("Enter line to append: ")
line4 = input("Enter another line to append: ")
file.write(line3 + "\n")
file.write(line4 + "\n")
file.close()

print("\nFile content:")
file = open("myfile.txt", "r")
for line in file:
    print(line.strip())
file.close()
