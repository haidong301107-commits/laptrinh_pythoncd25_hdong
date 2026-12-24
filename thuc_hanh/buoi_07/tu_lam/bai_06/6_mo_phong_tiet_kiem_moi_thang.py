
muc_tieu = int(input("Nhap so tien muc tieu: "))
tien_gui = int(input("Nhap so tien gui moi thang: "))

tong_tien = 0
so_thang = 0

while tong_tien < muc_tieu:
    tong_tien += tien_gui
    so_thang += 1

print("So thang can gui:", so_thang)
print("So tien da gui:", tong_tien)
