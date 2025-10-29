names=[]
grades=[]

def add_student(name,grade):
    names.append(name)
    grades.append(grade)

def update_grades(name,new_grade):
    if name in names:
        index= name.index(name)
        grades[index]= new_grade
    else:
        print("student not found")

name1 = input("Enter First Student name: ")
grade1 = int(input("Enter Grade for "+name1+":"))
add_student(name1, grade1)

name2 = input("Enter Second Student name: ")
grade2 = int(input("Enter Grade for "+name2+":"))
add_student(name2, grade2)

update_name = input("Enter Students name to update Grades: ")
new_grade= int(input("Enter new Grade:"))
update_grades(update_name, new_grade)


print("Students: ", names)
print("Grades: ",grades)
