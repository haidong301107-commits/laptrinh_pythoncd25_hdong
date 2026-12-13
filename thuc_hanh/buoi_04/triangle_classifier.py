a=int(input("Nhập cạnh a: "))
b=int(input("Nhập cạnh b: "))
c=int(input("Nhập cạnh c: "))
if a>0 and b>0 and c>0:
    if a+b>c and a+c>b and b+c>a:
        if a==b==c:
            print("Tam giác đều")
        elif a==b or a==c or b==c:
            print("Tam giác cân")
        else:
            print("Tam giác thường")
    else:
        print("Không phải là tam giác")