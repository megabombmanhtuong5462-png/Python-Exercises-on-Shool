#Luyện tập 1:
n = int(input("Nhập số tự nhiên n: "))
a = list(map(float, input("Nhập dãy số bất kì: ").split()))
print(sum(a))

#Luyện tập 2:
s = input("Nhập user name của bạn: ").split()
n = len(s) - 1
print("Họ đệm:",*s[:n])
print("Tên:",*s[n:])

#---------------------------- TIẾP TỤC BÀI 25 ----------------------------#