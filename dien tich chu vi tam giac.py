import math
#tinh theo cách thông thường
a = float(input("Nhap he so a: "))
b = float(input("Nhap he so b: "))
c = float(input("Nhap he so c: "))

chuvi=a+b+c
p=chuvi/2
dientich=math.sqrt((p-a)*p*(p-b)*(p-c))
 
print("chu vi va dien tich lan luot la", chuvi," va", dientich)
#tính theo hệ tọa độ

