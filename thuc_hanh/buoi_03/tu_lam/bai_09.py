
soGio = int(input("Nhập số giờ gửi xe: "))

if soGio <= 0:
    ketQua = "Không hợp lệ"
elif soGio <= 2:
    ketQua = 5000
else:
    ketQua = 5000 + (soGio - 2) * 2000

print("Tiền gửi xe:", ketQua)
