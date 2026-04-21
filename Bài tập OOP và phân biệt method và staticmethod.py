# Bài tập OOP và phân biệt method và static method
#bài tập 1 tạo class đơn giản 
'''
class SimpleClass:
    #attribute
    i=3
    #_innit_ : tạo ra đối tượng ta cần 
    def __init__(self):
        self.j = 6# thuộc tính j
    #method
    def In_ra(self):
        print(self.j)

objectA=SimpleClass()
objectB=SimpleClass()

objectA.In_ra()
print(objectB.i)

objectA.i=100
objectB.j=500
print(objectA.i)
objectB.In_ra()
#truy cập phương thức khôn phải static
#SimpleClass.In_ra() : không được sử dụng kiểu này

class SimpleClass2:
    def __init__(self):
        self.name="Tung"

    #method
    def hello(self):
        print("hello"+ self.name)
    
    #static method sử dụng @
    @staticmethod
    def hi(name):
        print("Hi"+ name)
objectC =SimpleClass2()
objectD=SimpleClass2()

objectC.hello()
objectC.hi("Peter")

#SimpleClass2.hello() : lỗi vì không phải là static
SimpleClass2.hi("petrr")
'''
#Bài tập xây dựng class Ngày,Tháng,Năm và các phương thức cho biết ngày bao nhiêu trong năm và staticmethod số ngày trong tháng
class Ngay:
    def __init__(self,gt_ngay,gt_thang,gt_nam):
        self.ngay = gt_ngay
        self.thang= gt_thang
        self.nam= gt_nam
    #xác định số ngày của tháng bằng method
    @staticmethod
    def soNgayCuaThang(thang,nam):
        if thang in [1,3,5,7,8,10,12]:
            return 31
        elif thang in [2,4,6,9,11]:
            return 30
        elif thang == 2:
            if(nam%400==0 or(nam%4 ==0 and nam%100!=0)):
                return 28
        else:
            return 29

    def ngayTrongNam(self):
        #tính giá trị ngày cua tháng trước
        giaTriNgayTrongNam =0
        #tính tổng số lượng ngày của tháng trước đó
        for x in range(1, self.thang):
            giaTriNgayTrongNam += self.soNgayCuaThang(self.thang, self.nam)
        #Cộng thêm số ngày của tháng hiện tại
            giaTriNgayTrongNam += self.ngay
        #Trả kết quả 
        return giaTriNgayTrongNam

ngayA=Ngay(19, 9, 2002)
print(ngayA.ngayTrongNam())
    

