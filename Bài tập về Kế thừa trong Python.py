# Bài tập về Kế thừa trong Python

class DongVat:
    def __init__(self,ten,loai,chieurong,chieucao,cannang):
        self.ten=ten
        self.loai=loai
        self.chieurong =chieurong
        self.chieucao = chieucao
        self.cannang = cannang

# phat ra tiếng kêu
    def tiengNoi(self):
        print("Không có tiếng")

    def inRa(self):
        print("Loại :{0}, Tên:{1},Chiều rộng= {2} ,Chiều Cao={3} ,Cân nặng={4}".format(self.loai, self.ten,self.chieurong,self.chieucao, self.cannang))

a1= DongVat("Con Người","Tú","","180cm","90kg")
a1.inRa()
a1.tiengNoi()
#Kế thừa DongVat
class Dog(DongVat):
    #constructor của lớp con:
    def __init__(self,ten,chieurong,chieucao,cannang, isChampion):
        #gọi contructor của lớp cha
        DongVat.__init__(self,"Chó",ten,chieurong,chieucao,cannang)
        #gán giá trị cho các thuộc tính bổ xung
        self.isChampion =isChampion
    #override method
    def tiengNoi(self):
        print("{0}: auau ".format(self.ten))
cho1=Dog("TuBeo","80cm","36cm","30kg",True)
cho1.tiengNoi()
cho1.inRa()
#Mèo
class Cat(DongVat):
    #constructor của lớp con:
    def __init__(self,ten,chieurong,chieucao,cannang):
        #gọi contructor của lớp cha
        DongVat.__init__(self,"Mèo",ten,chieurong,chieucao,cannang)
    #override method
    def tiengNoi(self):
        print("{0}: eoeo ".format(self.ten))
     
meo1=Cat("dungBeo","70cm","26cm","9kg")
meo1.tiengNoi()
meo1.inRa()    
