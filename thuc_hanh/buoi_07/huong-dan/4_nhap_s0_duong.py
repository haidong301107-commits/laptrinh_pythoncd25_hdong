while True:
    try:
        n=int(input())
    except ValueError:
        print("Sai kiu")
        continue
    if n<0:
        print("Sai gia tri")
        continue
    break
print(n)