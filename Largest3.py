num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))
num3 = int(input("Enter Third Number: "))

if num1>=num2 and num1>=num3:
    print("Largest number is: ", num1)
elif num2>=num1 and num2>=num3:
    print ("Largest number is: ",num2)
else:
    print("largest number is: ", num3)

nu1 = int(input("Enter First Number: "))
nu2 = int(input("Enter Second Number: "))
nu3 = int(input("Enter Third Number: "))
print("Smallest number is:", min(nu1,nu2,nu3)) /method2