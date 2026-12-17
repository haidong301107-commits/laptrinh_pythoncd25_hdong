
import math
def la_tam_giac(a, b, c):
    return (a > 0 and b > 0 and c > 0
            and a + b > c
            and a + c > b
            and b + c > a)

def tinh_khu_dat(a, b, c):
    chu_vi = a + b + c
    p = chu_vi / 2

    dien_tich = math.sqrt(p * (p - a) * (p - b) * (p - c))

    return chu_vi, dien_tich

def tinh_so_cuon(chu_vi, do_dai_cuon=10):
    return math.ceil(chu_vi / do_dai_cuon)

def main():
    a = float(input("Nhập cạnh a: "))
    b = float(input("Nhập cạnh b: "))
    c = float(input("Nhập cạnh c: "))

    if not la_tam_giac(a, b, c):
        print("Không phải tam giác")
        return

    chu_vi, dien_tich = tinh_khu_dat(a, b, c)
    so_cuon = tinh_so_cuon(chu_vi)

    print(f"Chu vi: {chu_vi:.2f}")
    print(f"Diện tích: {dien_tich:.2f}")
    print(f"Số cuộn lưới cần mua: {so_cuon}")


main()
