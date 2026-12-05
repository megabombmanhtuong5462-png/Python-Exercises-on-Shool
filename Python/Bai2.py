import sys
ss = int(input("Nhập số giây: "))

ngay = ss // 86400
ss %= 86400

gio = ss // 3600
ss %= 3600

phut = ss // 60
ss %= 60

print(f"{ngay} ngày, {gio} giờ, {phut} phút, {ss} giây")