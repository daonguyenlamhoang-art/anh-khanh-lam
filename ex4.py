# 1 Phân tích và thiết kế giải pháp
# Phân tích Input/Output
# Input
# Người dùng nhập từ bàn phím:
# Họ tên bệnh nhân → kiểu str
# Mã bệnh án → kiểu str
# Khoa/Phòng khám → kiểu str
# Output
# Hệ thống hiển thị:
# Phiếu khám bệnh điện tử
# Thông tin bệnh nhân đã nhập
# Thông báo tiếp nhận thành công
# Đề xuất giải pháp

# Chương trình sẽ:
# Dùng input() để nhập dữ liệu
# Lưu dữ liệu vào biến
# Dùng print() để hiển thị phiếu khám

# Bắt đầu
# Nhập họ tên bệnh nhân
# Nhập mã bệnh án
# Nhập khoa/phòng khám
# Hiển thị phiếu khám bệnh
# Hiển thị thông báo tiếp nhận thành công
# Kết thúc

# 2 Code  hoàn chỉnh


patient_name = input("Nhập họ tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print("\n===================================")
print("      PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("===================================")
print("Họ tên bệnh nhân :", patient_name)
print("Mã bệnh án       :", medical_code)
print("Khoa/Phòng khám  :", department)
print("===================================")
print("Tiếp nhận bệnh nhân thành công!")