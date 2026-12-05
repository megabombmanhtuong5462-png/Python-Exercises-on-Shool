# Luyện tập 2
n = int(input("Nhập số nguyên n: "))
tich = 1
for i in range(1, n + 1):
    tich *= i    
print(f"Tích 1 x 2 x 3 x ... x n là: {tich}")

#vận dụng 1
n = int(input("Nhập số nguyên n: "))
s = 0
for i in range(1, n + 1):
    s += 1 / i
print(f"Tổng 1 + 1/2 + 1/3 + ... + 1/n là: {s}")

#Vận dụng 2
n = int(input("Nhập số nguyên n: "))
s = 0
for i in range(1, n + 1):
    s += i ** 3
print(f"Tổng 1^3 + 2^3 + 3^3 + ... + n^3 là: {s}")

# ------------------------------------ HẾT BÀI 20 ------------------------------------ #