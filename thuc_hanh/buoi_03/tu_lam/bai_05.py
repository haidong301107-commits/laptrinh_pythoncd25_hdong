
donHang = int(input("Nhập giá trị đơn hàng: "))

phiShip = 0 if donHang >= 200000 else 15000
tongTien = donHang + phiShip

print("Phí giao hàng:", phiShip, "đồng")
print("Tổng tiền phải trả:", tongTien, "đồng")
