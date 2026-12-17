
def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ty_le_loi = (so_loi / tong_so) * 100

    if ty_le_loi <= 5:
        ket_qua = True
    else:
        ket_qua = False

    return so_dat, ty_le_loi, ket_qua
tong_so = int(input("Nhap tong so san pham: "))
so_loi = int(input("Nhap so san pham loi: "))


so_dat, ty_le_loi, ket_qua = phan_tich_lo_hang(tong_so, so_loi)

print(so_dat)
print(f"{ty_le_loi:.2f}%")

if ket_qua:
    print("Dat yeu cau")
else:
    print("Khong dat yeu cau")
