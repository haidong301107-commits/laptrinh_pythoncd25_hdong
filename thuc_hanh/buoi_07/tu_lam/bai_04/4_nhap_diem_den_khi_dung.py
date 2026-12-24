
tong = 0
dem = 0

while True:
    diem = float(input("Nhap diem: "))

    if diem == -1:
        break

    if diem < 0 or diem > 10:
        continue

    tong += diem
    dem += 1

if dem == 0:
    print("Khong co")
else:
    trung_binh = tong / dem
    print("So luong diem hop le:", dem)
    print("Diem trung binh:", format(trung_binh, ".2f"))
