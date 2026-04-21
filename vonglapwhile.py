#Yeu cau nguoi dung nhap vao 1 so nguyen duong n neu sai nhap lai
n=-1
while n <= 0:
    n=int(input("Nhập vào n: "))

i=0
tong=0
while i<=n:
    tong +=i
    i+=1
print(tong)

# while break else
j=0
while j<=10:
    print(j, "Ben trong vong lap")
    j+=1
    if (j>6) :break
else:
    print(j,"Ben ngoai vong lap")

# Bai tap chuyển từ hệ thập phân sang hệ nhị phân
n=-1 # để khởi tạo giá trị đầu tiên cho biến n
while (n<=0):
    n=int(input("Nhap n vao: "))

ketqua="" #ban dau chuoi ketqua bang rỗng
while (n>0):
    ketqua=str(n%2)+ketqua #đảo ngược chuỗi 
    print("n%2= ",n%2)
    n=n//2
    print("n= ",n)
print("ket qua la :", ketqua)
#chuyen nhị phan sang thập phân
binary = input("Nhap so nhi phan: ")

decimal = 0
power = 0

for digit in reversed(binary):
    decimal += int(digit) * (2 ** power)
    power += 1

print("So thap phan:", decimal)  
