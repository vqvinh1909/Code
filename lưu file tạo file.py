#open()
# ghi file
with open("student.txt", "w") as f:
    f.write("Vinh\n")
    f.write("Nam\n")
    f.write("An\n")

# đọc file
with open("student.txt", "r") as f:
    for line in f:
        print(line.strip())