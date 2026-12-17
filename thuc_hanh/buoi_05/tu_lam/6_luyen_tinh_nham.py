
import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    tong = a + b

    return a, b, tong
def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    if tra_loi == dap_an:
        return diem_dung
    else:
        return 0

def main():
    a, b, dap_an = tao_cau_hoi()

    tra_loi = int(input(f"Tính: {a} + {b} = "))

    if tra_loi == dap_an:
        print("Chính xác!")
    else:
        print("Chưa đúng.")

    print("Đáp án là:", dap_an)

    diem = cham_cau_tra_loi(tra_loi, dap_an)
    print("Điểm:", diem)


main()
