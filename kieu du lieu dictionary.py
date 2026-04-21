#kieu du lieu dictionary
student = {
    "name": "Vinh",
    "age": 21,
    "major": "IT"
}

print(student)
print(student["age"])
x= student.get("name");print(x)
#thay đổi,thêm giá trị
student["maLop"]="A1";print(student)
student.update({"maLop": "A2","xep loai":"Gioi"});print(student)
#xóa đi 
student.pop("age");print(student)
student.popitem();print(student)
del student["maLop"];print(student)



for x in student:
    print(x,)
print("\n")
for x in student.values():
    print(x)
print("\n")
for x in student.keys():
    print(x)
print("\n")
for x,y in student.items():
    print(x,y)

