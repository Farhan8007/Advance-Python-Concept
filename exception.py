num1=int(input("Enter the value of no 1 ="))
num2= int(input("Enter the value of no 2 ="))

try:
    div=num1/num2
    print("Division = ",div)
except ZeroDivisionError:
    print("no. cannot be divided by zero")   

finally:
    print("Code run successfully") 