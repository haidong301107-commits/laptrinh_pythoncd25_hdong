try:
    a = float(input("Nhập số thứ nhất: "))
    b = float(input("Nhập số thứ hai: "))
    c = float(input("Nhập số thứ ba: "))
except Exception as e:
    print("Có lỗi xảy ra:", e)
else:
    trung_binh = (a + b + c) / 3

    print("Trung bình cộng là:", trung_binh)

 