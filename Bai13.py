#Vận dụng 2:
n = int(input("Nhập số học sinh: "))
name = []
dem = 0

for i in range(n):
    ten = input("Nhập họ và tên: ")
    name.append(ten)
for c in name:
    if c.split()[-1] == "Hương":
        dem += 1
print("Số bạn tên Hương là:", dem)
#---------------------------- HẾT BÀI 24 ----------------------------#