# cách sử dụng Try Except
try: #Đoạn code dự đoán có lỗi
    a =int(input("Nhập vào số nguyên a "))
    print(str(a)+'+5= '+ str(a+5))
except: #Hành động khi lỗi xảy ra
    print("Nhập số nguyên vào ")

try:
    b =int(input("Nhập vào số nguyên b "))
    print(str(b)+'+3= '+ str(b+3))
except Exception as e : #Thông báo lỗi cụ thể
    print(e)
else:
    print("Không có lỗi xảy ra")
finally:
    print("Kết thúc chương trình ")