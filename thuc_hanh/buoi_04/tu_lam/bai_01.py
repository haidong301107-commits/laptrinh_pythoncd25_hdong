try:
    n = int(input("Nhập số nguyên : "))
    if(n % 2 == 0):
        print("Số chẵn")
    else:
        print("Số lẻ")  
except ValueError:
    print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")