try:
    thanh_vien = input("Có phải thành viên (true/false): ")
    da_tra_phi = input("Đã trả phí (true/false): ")
    quan_tri_vien = input("Có phải quản trị viên (true/false): ")

    if thanh_vien not in ["true", "false"] or da_tra_phi not in ["true", "false"] or quan_tri_vien not in ["true", "false"]:
        raise ValueError

    if (thanh_vien == "true" and da_tra_phi == "true") or quan_tri_vien == "true":
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")

except ValueError:
    print("Dữ liệu không hợp lệ!")