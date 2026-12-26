#Luyện tập 1
# Xóa phần tử cuối cùng của danh sách là: del a[len(a)-1]

#Luyện tập 2
#Có thể thêm phần từ vào đầu danh sách bằng cách: a.insert(0, x) hoặc a = [x] + a (x là phần tử cần thêm vào)

#Vận dụng

#Tìm chỉ số bằng index (.index)
#Tìm max của mảng a bằng max(a)

a = list(map(int, input("Nhập mảng số nguyên a: ").split()))
print("Chỉ số và phần tử lớn nhất của mảng a là: ", a.index(max(a)), ";" , max(a))

# --------------------------------- HẾT BÀI 22 --------------------------------- #