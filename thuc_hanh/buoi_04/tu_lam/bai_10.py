try:
   tuoi_nhap =input("Nhập tuổi của bạn: ")
   tuoi = int(tuoi_nhap)
except Exception as e:
    print("Có lỗi xảy ra:", e)
else:
    if tuoi > 0:
        print("Tuổi của bạn là:", tuoi)
        