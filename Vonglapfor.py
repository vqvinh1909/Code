"""
numbers = [1,2,3,4,5]

for n in numbers:
    print(n)
# tính tổng
n=int(input("Nhap n vao "))
tong = 0
for i in range(n+1):
    tong+=i
print("Tổng la ",tong)
"""
# vòng lặp lồng nhau in bảng cửu chương
for j in range(1,10):
    print("Bảng cửu chương", j)
    for i in range(1,11,1):
        print("{0} * {1}={2} ".format(i,j*i,j))


