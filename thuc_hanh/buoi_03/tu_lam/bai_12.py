
diem = float(input("Nhập điểm tổng kết: "))
vang = int(input("Nhập số buổi vắng: "))

if diem < 0 or diem > 10 or vang < 0:
    ketQua = "Không hợp lệ"
elif diem >= 9 and vang == 0:
    ketQua = "Học bổng A"
elif diem >= 8 and vang <= 1:
    ketQua = "Học bổng B"
else:
    ketQua = "Không đủ tiêu chí"

print("Kết quả:", ketQua)
