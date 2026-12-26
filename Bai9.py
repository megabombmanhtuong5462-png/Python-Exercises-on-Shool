#Vận dụng 1:
n = int(input("Nhập số tự nhiên n: "))
a = []
for i in range(1003):
    if i % 2 == 0:
        a.append(i)
for i in range(0, n):
    print(a[i], end = " ")
#---------------------------- TIẾP TỤC BÀI 23 ----------------------------#