import math

a = float(input("Nhap he so a: "))
b = float(input("Nhap he so b: "))
c = float(input("Nhap he so c: "))

if a == 0:
    if b == 0:
        print("Vo so nghiem" if c == 0 else "Vo nghiem")
    else:
        print("Mot nghiem:", -c/b)
else:
    delta = b*b - 4*a*c

    if delta < 0:
        print("Vo nghiem")
    elif delta == 0:
        print("Nghiem kep:", -b/(2*a))
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b + sqrt_delta) / (2*a)
        x2 = (-b - sqrt_delta) / (2*a)  
        print("Hai nghiem:", x1, "va", x2)