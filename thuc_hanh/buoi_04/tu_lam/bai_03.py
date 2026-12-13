try:
    nam = int(input("Nhập năm: "))

    if nam <= 0:
        ketQua = "Năm không hợp lệ"
    elif nam % 400 == 0:
        ketQua = "Năm nhuận"
    elif nam % 4 == 0 and nam % 100 != 0:
        ketQua = "Năm nhuận"
    else:
        ketQua = "Không phải năm nhuận"

        print("Kết quả:", ketQua)
except ValueError:
    print("Vui lòng nhập một số nguyên hợp lệ cho năm.")
