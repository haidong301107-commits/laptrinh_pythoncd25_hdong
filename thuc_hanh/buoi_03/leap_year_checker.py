nam = int(input("Nhap so nam: "))
if  (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
    print( nam,"la nam nhuan")
else:
    print(nam,"ko phai nam nhuan")