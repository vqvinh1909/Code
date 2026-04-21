#Function(Hàm)
def xinChao():
    print("Xin chào bạn nhé !")
    
xinChao()# gọi hàm
#Đối số(Tham số)
def xincheo(hovaten):
    print("xin chèo "+ hovaten)

xincheo("vu vinh")
# Nhiều tham số
def xincheof(ho,ten):
    print("xin chèo "+ ho +" "+ ten)

xincheof("vinh","vu")

#Khi không xác định được đối số chúng ta sử dụng dấu *
def thoikhoaBieu(*monHoc):
    print("Môn 1 "+monHoc[0])
    print("Môn 2 "+monHoc[1])
thoikhoaBieu("Toán","Lý","Hóa","Văn")
#tính tổng dựa vào hàm
def tinhTong(*giatri):
    sum=0
    for x in giatri:
        sum =sum+x
    print(sum)
tinhTong(1,2,3,4,5,1,2,3)

#nhiều đối số xác định thông qua tên

def hoTen(**hovaTen):
    print("Tên và Họ là "+ hovaTen["ho"])
hoTen(ho="vũ",ten="Vinh")
# sử dụng return
def tinhTich(*giaTri):
    tich=1
    for x in giaTri:
        tich=tich*x
    print(tich)
    return tich
tinhTich(3,4)

#Bai tap tìm UCLN
def ucln(a,b):
    while(a!=b):
        if(a>b):
            a=a-b
        else:
            b=b-a
        return a
print(ucln(36,32))
# Bai tap tinh tong n nhap tu ban phim
number=[]
n=1
while(True):
    try:
        n=int(input("Nhap so luong phan tu vao "))
    except:
        print("Nhap n >=1")
    if(n>=1):
        break

def nhap(n,number):
    for i in range(n):
        number.append(int(input("Nhap các giá trị vào "+ str(i) + " :" )))
def tinhTong(number):
    Sum=0
    for x in number:
        Sum+=x
    print(Sum)
    return Sum
nhap(n,number)
tinhTong(number)
#LAMDA FUNCTION
kiemtrasochan= lambda a :(a%2==0)
print(kiemtrasochan(4))
