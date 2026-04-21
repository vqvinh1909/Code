import random
# Kieu dữ liệu set

monHoc={"toán","lý","hóa"}
print(monHoc)
#Duyệt phần tử
for x in monHoc:
    print(x)
#thêm xóa phần tử
monHoc.add("sinh"); print(monHoc)
monHoc.remove("hóa");print(monHoc)

hocThem={"võ","chạy bộ"}
monHoc. update(hocThem);print(monHoc)
#Thêm list vào SET
hocphuDao=["gym","múa","múa"]
monHoc.update(hocphuDao);print(monHoc) #Không trùng dữ liệu

#Bài tập xây dụng chương trình tạo số điện thoại để rút thăm trúng thưởng
thungThuong=set()

while(True) :
    print("---Menu---")
    print("Chọn chức năng thực hiện")
    print("1-Thêm số điện thoại để dự thưởng")
    print("2-Xóa số điện thoại từ thùng phiếu dự thưởng")
    print("3-Quay số ngẫu nhiên để lấy ra 1 số điện thoại nhận thưởng ")
    print("4-Kết thúc chương trình")
    luachon = int(input())

    if(luachon == 1):
        sodienthoai=int(input("Nhập số điện thoại của bạn: "))
        thungThuong.add(sodienthoai)
    elif(luachon == 2):
        sodienthoai=int(input("Nhập số điện thoại của bạn: "))
        thungThuong.discard(sodienthoai)
    elif(luachon == 3):
        index=random.randint(0,len(thungThuong)-1)#them thu vien random
        print("vị trí số điện thoại được thưởng là: ")
        i=0
        for x in thungThuong:
            if (i==index):
                break
            i+=1
            print("Chúc mừng số điện thoại "+ x +" đã trúng thưởng") 
            thungThuong.discard(x)
    else:
        break
    x= input("Nhấn 1 phím bất kì để tiếp tục ")
        
