#Vận dụng 2:
n = int(input("Nhập số tự nhiên n: "))

F = [0, 1]
for i in range(2, n):
    F.append(F[i - 1] + F[i - 2])
print(*F)
#---------------------------- HẾT BÀI 23 ----------------------------#