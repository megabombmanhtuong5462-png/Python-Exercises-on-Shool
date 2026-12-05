#Vận dụng 1
ss = int(input("Nhập số giây ss: "))

ngay = ss // 86400
ss %= 86400

gio = ss // 3600
ss %= 3600

phut = ss // 60
ss %= 60

print(f"{ngay} ngày, {gio} giờ, {phut} phút, {ss} giây")

#Vận dụng 2
a, b, c = map(float, input("Nhập 3 số thực a, b, c: ").split())

if a + b > c and a + c > b and b + c > a:
    chuvi = a + b + c
    p = chuvi / 2
    s = (p * (p - a) * (p - b) * (p - c)) ** 0.5
    
    print(f"Chu vi của tam giác là: {chuvi}")
    print(f"Diện tích của tam giác là: {s}")
else:
    print("3 số a, b, c không hợp lệ.")