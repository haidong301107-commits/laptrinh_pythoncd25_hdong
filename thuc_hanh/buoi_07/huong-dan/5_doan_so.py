bi_mat=2
dem=0
while True:
    doan=int(input())
    dem=dem+1
    if doan<bi_mat:
        print("Nho qua lon hon")
    elif doan>bi_mat:
        print("lon qua nho lai")
    else:
        print("dung roi ne",dem)
        break