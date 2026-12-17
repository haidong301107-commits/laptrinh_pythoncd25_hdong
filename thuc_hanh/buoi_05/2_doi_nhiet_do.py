def doi_c_sang_f (do_c):
     return do_c *9/5+32
do_c =float(input("Nhập nhiệt độ (C): "))
do_f = doi_c_sang_f(do_c)
print("Nhiệt độ tương ứng (F):", do_f)