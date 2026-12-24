n=int(input("nhap so : "))
dem=0
tong=0
for i in range(1,n+1):
    if i%2==0: #so le i%2!=0
        dem=dem+1
        tong=tong+1
print(dem)
print(tong)