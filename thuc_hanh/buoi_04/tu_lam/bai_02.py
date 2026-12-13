try:
    tuoi = int(input("Nhập tuổi của bạn: "))
    if tuoi < 0:
        print("Tuổi không hợp lệ. Vui lòng nhập tuổi từ 0 trở lên.")
    elif tuoi >= 18:
        print("Trưởng thành")
    else:
        print("chưa trưởng thành")
except ValueError:
    print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")
    