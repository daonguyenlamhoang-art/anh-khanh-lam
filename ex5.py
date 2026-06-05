# 1 Phân tích và Đề xuất giải pháp
# Input
# Mã bệnh nhân → str
# Nhiệt độ → str
# Nhịp tim → str
# Output
# Mã bệnh nhân → str
# Nhiệt độ → float
# Nhịp tim → int

# Giải pháp 1: Ép kiểu trực tiếp
# temperature = float(input("Nhập nhiệt độ: "))
# heart_rate = int(input("Nhập nhịp tim: "))
# Ưu điểm:
# Ngắn gọn
# Ít biến
# Nhược điểm:
# Khó debug

# Giải pháp 2: Lưu rồi ép kiểu
# temperature_input = input("Nhập nhiệt độ: ")
# heart_rate_input = input("Nhập nhịp tim: ")
# temperature = float(temperature_input)
# heart_rate = int(heart_rate_input)
# Ưu điểm:
# Dễ kiểm tra lỗi
# Nhược điểm:
# Code dài hơn
# Chọn giải pháp

# Chọn Giải pháp 2 vì dễ kiểm tra dữ liệu và phù hợp môi trường bệnh viện.
# # 2 Code hoàn chỉnh

patient_id = input("Nhập mã bệnh nhân: ")
temperature_input = input("Nhập nhiệt độ cơ thể: ")
heart_rate_input = input("Nhập nhịp tim: ")

temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

print("\n===== THÔNG TIN SINH HIỆU =====")
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ:", temperature)
print("Kiểu dữ liệu nhiệt độ:", type(temperature))
print("Nhịp tim:", heart_rate)
print("Kiểu dữ liệu nhịp tim:", type(heart_rate))