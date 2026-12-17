def tinh_tien(so_luong,don_gia=10000):
    return so_luong * don_gia
print(tinh_tien(2))
print(tinh_tien(2,12000))
print(tinh_tien(so_luong=3,don_gia=12000))

so_luong = int(input("Nhập số lượng: "))
don_gia = float(input("Nhập đơn giá: "))
tong_tien = tinh_tien(so_luong,don_gia)
print("Tổng tiền phải trả:", tong_tien)