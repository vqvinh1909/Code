x=int(input("x= "))
if x>=0: 
    print("X la so duong")

if x%2==0:
    print("X la so chan")
else:
    print("x la so le")

diem=float(input("nhap diem vao "))
if diem>9:
    print("học sinh xuat sắc")
elif diem<9 and diem>8.5:
    print("học sinh giỏi ")
elif diem<8.5 and diem >6:
    print("học sinh khá")
else: 
    print("ngu")