#Câu lệnh break
for i in range(1,10):
    for j in range(2,10):
        print("{0}*{1}={2}".format(i,j,i*j))
        if j>6:
            break
    print("\n")
#câu lệnh continue
for n in range (0,10):
    if(n%2==1):
        continue
    print(n)
