
import random
def may_chon():
    return random.choice(["keo", "bua", "bao"])

def xac_dinh_ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (nguoi == "keo" and may == "bao") or \
         (nguoi == "bua" and may == "keo") or \
         (nguoi == "bao" and may == "bua"):
        return "Thắng"
    else:
        return "Thua"

def main():
    nguoi = input("Nhập lựa chọn (keo, bua, bao): ").strip().lower()

    if nguoi not in ["keo", "bua", "bao"]:
        print("Không hợp lệ")
        return

    may = may_chon()

    ket_qua = xac_dinh_ket_qua(nguoi, may)

    print("Máy chọn:", may)
    print("Kết quả:", ket_qua)


main()
