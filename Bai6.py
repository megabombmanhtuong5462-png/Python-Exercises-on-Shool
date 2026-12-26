#Luyện tập 1
#Cách dùng for

a = [1]
for i in range(1, 101):
    a.append(a[i - 1] + 3)
Max = a[0]
for i in range(a.__len__()):
    if a[i] < 100 and a[i] > Max:
        Max = a[i]
print("Số lớn nhất trong dãy mà <100 là:", Max)

#Cách dùng while
a = 1
while a < 100:
    a += 3
print("Số lớn nhất trong dãy mà <100 là:", a - 3)

#Luyện tập 2
i = 0
d = 0
while i <= 100:
    if i % 5 == 0 or i // 3 == 1:
        d += 1
    i += 1
print("Số lượng số thỏa đề bài là:", d)

#Vận dụng
i = 1
while i <= 100:
    print(i, end = " ")
    if i % 10 == 0:
        print()
    i += 1
# --------------------------------- HẾT BÀI 21 --------------------------------- #