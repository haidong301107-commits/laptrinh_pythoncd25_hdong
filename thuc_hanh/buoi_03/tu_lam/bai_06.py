
gio = int(input("Nhập giờ: "))
soSach = int(input("Nhập số sách: "))

ketQua = "Mở quầy" if 8 <= gio <= 16 and soSach >= 1 else "Chưa mở"

print(ketQua)
