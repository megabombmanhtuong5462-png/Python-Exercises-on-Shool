#Luyện tập 1
#Câu a):

x = int(input("Nhập số nguyên x: "))
if x > 0 and x < 10:
    print("Số x thuộc đoạn (0, 10)")
else:
    print("Số x không thõa điều kiện đề bài cho!")
#Câu b):

y = int(input("Nhập số nguyên y: "))
if y < 1 or  y > 2:
    print("Số y không thuộc đoạn [1, 2]")
else:
    print("Số y không thõa điều kiện đề bài cho!")
#Câu c):

z = int(input("Nhập số nguyên z: "))
if z >= 0 and z <= 1:
    print("Số z thuộc đoạn [0, 1]")
elif z >= 5 and z <= 10:
    print("Số z thuộc đoạn [5, 10]")
else:
    print("Số z không thõa điều kiện đề bài cho!")

#Luyện tập 2
#Câu a):
m, n = map(int, input("Nhập 2 số nguyên m, n: ").split())
if 100 % m == 0 and n % 5 != 0:
    print("Số m, n là số cần tìm!")
else:
    print("Số m, n không phải là số cần tìm!")

#Câu b):
M = int(input("Nhập số nguyên m:"))
if M % 100 == 0 and M % 400 != 0:
    print("Số m là số cần tìm!")
else:
    print("Số m không phải là số cần tìm!")

#Câu c):
N = int(input("Nhập số nguyên N:"))
if N % 3 == 0 or (N  % 3 != 0 and N % 4 == 0):
    print("Số n là số cần tìm!")
else:
    print("Số n không phải là số cần tìm!")
    
#Vận dụng 1
x = int(input("Nhập số kg cam: "))
if x < 5:
    money = x * 12000
else:
    money = x * 10000
print(f"Số tiền phải trả là: {money} VNĐ")

#Vận dụng 2
year = int(input("Nhập năm cần tính: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(f"Năm {year} là năm nhuận")
else:
    print(f"Năm {year} không phải là năm nhuận")
    
# ------------------------------------ HẾT BÀI 19 ------------------------------------ #