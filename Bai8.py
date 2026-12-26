#Luyện tập 1
a = [1, 2, 2, 3, 4, 5, 5]

#Câu a):
a.insert(1, 1)

#Câu b):
a.insert(4, 3)
a.insert(6, 4)

print(a)

#Luyện tập 2
A = list(map(int, input("Nhập dãy số A cho trước: ").split()))
n = len(A)

if n % 2 == 1:
    A.remove(A[n // 2])
    print(A)
else:
    A.remove(A[n // 2 - 1])
    A.remove(A[n // 2 - 1])
    print(A)
#---------------------------- TIẾP TỤC BÀI 23 ----------------------------#