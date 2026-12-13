try:
    so_luong =int(input("Nhập số nguyên: "))
except ValueError:
     print("Vui lòng nhập một số nguyên. ")
else:
    if so_luong >=0:
     print("Đã Nhận : ", so_luong)
    else:
     print("Số lượng không hợp lệ(không âm ).")
