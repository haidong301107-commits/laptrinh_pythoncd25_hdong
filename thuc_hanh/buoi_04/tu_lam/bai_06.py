try:
    a=float(input("Nhập cạnh a: "))
    b=float(input("Nhập cạnh b: "))
    c=float(input("Nhập cạnh c: "))
    if a<=0 or b <=0 or c<=0 or a+b <= c or a+c <= b or b+c <= a:
        print("Không hợp lệ")
    else:
        deu = abs(a-b) < 0.0001 and abs(b-c)<0.0001
        if deu:
            print("Tam giác đều")
        else:
            vuong = abs(a**2 + b**2 - c**2) < 0.0001 or abs(a**2 + c**2 - b**2) < 0.0001 or abs(b**2 + c**2 - a**2) < 0.0001
            if vuong:
                print("Tam giác vuông")
            else:
                can = abs(a-b) < 0.0001 or abs(a-c)<0.0001 or abs(b-c)<0.0001
                if can:
                    print("Tam giác cân")
                else:
                    print("Tam giác thường")
except ValueError:
    print("Vui lòng nhập một số hợp lệ cho các cạnh tam giác.")
           