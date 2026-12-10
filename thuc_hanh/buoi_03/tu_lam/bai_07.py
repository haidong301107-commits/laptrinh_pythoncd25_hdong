
tuoi = int(input("Nhập tuổi: "))

ketQua = "Vé ưu tiên" if 0 <= tuoi <= 5 or tuoi >= 65 else "Vé thường"

print("Kết quả:", ketQua)
