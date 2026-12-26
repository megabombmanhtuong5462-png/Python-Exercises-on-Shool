n = int(input("Nhập n học sinh: "))
ds = []
dem = 0

for i in range(n):
    ten = input("Nhập tên học sinh: ")
    ds.append(ten)
    
ten = input("Nhập tên cần tìm: ")
for c in ds:
    if c.split()[-1] in ten:
        dem += 1
print("Số bạn cùng tên", ten, "là:", dem)
#---------------------------- HẾT BÀI 25 ----------------------------#