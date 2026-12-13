try:
    a=float(input("Nhập cạnh a: "))
    b=float(input("Nhập cạnh b: "))
    c=float(input("Nhập cạnh c: "))
    if a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a:
        print("Đây là tam giác")
    else:
        print("Không phải là tam giác")
except ValueError:
    print("Vui lòng nhập một số hợp lệ cho các cạnh tam giác.")