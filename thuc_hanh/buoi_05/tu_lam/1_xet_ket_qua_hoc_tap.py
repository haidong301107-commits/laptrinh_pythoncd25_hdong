
def tinh_diem_trung_binh(diem_1, diem_2, diem_3):
    return (diem_1 + diem_2 + diem_3) / 3

def du_dieu_kien(diem_1, diem_2, diem_3):
    dtb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)

    if dtb >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3:
        return True
    else:
        return False

diem_1 = float(input("Nhap diem bai 1: "))
diem_2 = float(input("Nhap diem bai 2: "))
diem_3 = float(input("Nhap diem bai 3: "))

dtb = tinh_diem_trung_binh(diem_1, diem_2, diem_3)

print(f"Diem trung binh: {dtb:.2f}")

if du_dieu_kien(diem_1, diem_2, diem_3):
    print("Dat")
else:
    print("Chua dat")
