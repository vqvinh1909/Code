chuoi="xin chao helo tat ca moi Nguoi helo"
chuoi1='helo'
chuoi2="""aasdjh
    asdasjhdg
    askdjhasdk"""
# gop chuoi
chuoigop=chuoi +" "+chuoi2
print(chuoigop)
# cat chuoi
print(chuoi[2:6])
# do dai chuoi
print(len(chuoi))
#lap lai chuoi
chuoilaplai=chuoi1*4;print(chuoilaplai)
# tach chuoi
print(chuoi.split())
#kiem tra chuoi co chua chuoi khac khong 
if chuoi1 in chuoi:
    print("Chuoi chua chuoi1")
else:
    print("chuoi khong chua chuoi 1")
#viet hoa viet thuong
print(chuoi.upper())
print(chuoi.lower())
print(chuoi.capitalize())
#tim kiem chuoi
print(chuoi.find("helo"))
#dem bao nhieu gia tri cua str
print(chuoi.count("helo"))
#thay the gia tri
print(chuoi.replace("helo","HELO"))
