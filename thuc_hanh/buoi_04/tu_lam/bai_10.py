try:
    tuoi = int(input("Nhập tuổi của bạn: "))
    if tuoi < 0:
        print("Tuổi không hợp lệ!")
    else:
        print("Tuổi của bạn là:", tuoi, "tuổi")
except ValueError:
    print("Cần Nhâp một số nguyên hợp lệ!")