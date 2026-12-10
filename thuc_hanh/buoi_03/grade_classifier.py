diem=float(input("Nhập điểm của sinh viên: "))
if not (0 <= diem <= 100):
    print("Điểm không hợp lệ. Vui lòng nhập điểm từ 0 đến 10.")
else:
    if diem >=90:
        print("Sinh viên xếp loại xuất sắc.")
    elif diem >=80:
        print("Sinh viên xếp loại giỏi.")   
    elif diem >=70:
        print("Sinh viên xếp loại khá.")
    elif diem >=50: 
        print("Sinh viên xếp loại trung bình.")
    else:
        print("Sinh viên xếp loại yếu.")
        