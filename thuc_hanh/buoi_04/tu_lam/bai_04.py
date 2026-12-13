try:
    diem = float(input("Nhập điểm: "))

    if diem < 0 or diem > 100:
        ketQua = "Điểm không hợp lệ"
    elif diem >= 90:
        ketQua = "Xuất sắc"
    elif diem >= 80:
        ketQua = "Giỏi"
    elif diem >= 70:
        ketQua = "Khá"
    elif diem >= 50:
        ketQua = "Trung bình"
    else:
        ketQua = "Yếu"

    print("Xếp loại:", ketQua)
except ValueError:
    print("Vui lòng nhập một số hợp lệ cho điểm.")