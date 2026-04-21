# Bài tập xây dựng từ điển
tudien={}
while (True) :
    print("Lựa chọn chức năng ")
    print("1- Thêm từ vựng vào từ điển ")
    print("2- Tra từ điển ")
    print("3- Cập nhập ý nghĩa ")
    print("4- Xóa đi 1 từ vựng ")
    print("5- Xóa đi toàn bộ từ điển ")
    print("6- In ra màn hình toàn bộ từ vựng ")
    print("7- In ra màn hình toàn bộ từ điển ")
    print("8- kết thúc chương trình")

    luachon = int(input("Nhập lựa chọn "))
     
    if luachon == 1 or luachon == 3:#Nhập từ vựng và ý nghĩa
        tuvung=input("Nhập từ vựng vào ")
        ynghia=input("Nhập nghĩa vào ")
        tudien[tuvung]=ynghia
        print("đã thêm và cập nhập ")
    elif luachon == 2:
        tuvung=input("Nhập từ vựng vào ")
        print("y nghia la ", tudien[tuvung])
    elif luachon==4:
        tuvung=input("Nhập từ vựng cần xóa vào ")
        tudien.pop(tuvung)
        print("đã xóa từ thành công ")
    elif luachon==5:
        tuvung.clear()
        print("đã xóa toàn bộ dữ liệu ")
    elif luachon==6:
        print("In tất cả từ vựng có trong từ điển ")
        for x in tudien.keys():
            print(x)
    elif luachon==7:
        print("In tất cả từ vựng và ý nghĩa có trong từ điển ")
        for x,y in tudien.items():
            print(x,":",y)
    elif luachon==8:
        break
    else:
        print("Nhập lựa chọn không đúng ")
