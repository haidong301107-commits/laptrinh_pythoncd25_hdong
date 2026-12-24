
a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

i = max(a, b)

while True:
    if i % a == 0 and i % b == 0:
        print("Boi chung nho nhat:", i)
        break

    i += 1
