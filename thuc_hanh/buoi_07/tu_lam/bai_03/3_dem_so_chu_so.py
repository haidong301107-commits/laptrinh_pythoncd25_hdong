
n = int(input("Nhap n: "))

dem = 0

if n == 0:
    dem = 1
else:
    while n > 0:
        n = n // 10
        dem += 1

print("So chu so la:", dem)
