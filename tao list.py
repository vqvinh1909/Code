#tao list rỗng
emptyList=[]
# tạo đối tượng list rỗng
emptyList2 = list()
print(emptyList)
print(emptyList2)

# tạo list có dữ liệu 
colors=["red","blue","yellow","gray","white"]
print(colors)
print(colors[1])    #lấy giá trị cụ thể trong danh sách
print(colors[:])    #lấy tất cả giá trị
print(colors[1:2])  #lấy giá trị bằng x nhưng nhỏ hơn y
print(colors[0:3])
#thay thế ptu vào list
colors[2]="brown"
print(colors)
#thêm 
colors.append("yellow") ;print(colors)# them vào cuối
colors.insert(3,"hehe") ;print(colors)#thêm vào vị trí bất kỳ
#xóa
if "brown" in colors: #kiểm tra xem có phần tử này trong list không
    colors.remove("brown") ;print(colors)

colors.pop(3) ;print(colors)
del colors[2] ;print(colors)
print(len(colors)) #lấy ra độ dài của danh sách
print("màu đỏ có: ",colors.count("red")) #đếm có bao nhiêu màu đỏ trong danh sách

#đảo ngược list reverse
colors.reverse()
print(colors)

#sắp xếp lại 
colors.sort() ; print(colors) #theo chữ cái 
so=[1,2,3,65,4,2,6,3]; so.sort() ; print(so) # sắp xếp theo thứ tự số từ nhỏ đến lớn 
so.sort(reverse=True);print(so) #sắp xếp ngược lại

#Xóa hết dữ liệu trong list
colors.clear() ;print(colors)