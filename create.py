import json
student=list()
for i in range(3):
    students = dict()
    students["name"] = input("Enter name: ")
    students["age"] = input("Enter age: ")
    students["department"] = input("Enter department: ")
    print("Students added!!")
    student.append(students)
with open("student.json","w") as file:
    json.dump(student,file,indent=4)
for i in range(3):
    print(student[i]["name"])
