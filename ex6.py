# (1) Thiết kế kiến trúc & Luồng dữ liệu
# Các thông tin cần thu thập
# Tên biến	             Nội dung	         Kiểu dữ liệu
# patient_name	      Họ tên bệnh nhân	        str
# patient_id	        Mã bệnh nhân	        str
# body_temperature	   Nhiệt độ cơ thể	        float
# heart_rate	        Nhịp tim	            int
# body_weight	         Cân nặng	            float

# Bắt đầu
# Hiển thị lời chào
# Nhập thông tin bệnh nhân
# Ép kiểu dữ liệu
# Hiển thị phiếu khám bệnh
# Hiển thị log hệ thống
# Kết thúc

# 2 Code hoàn chỉnh

print("===== KIOSK KHAI BÁO Y TẾ =====")
patient_name = input("Nhập họ tên bệnh nhân (Ví dụ: Nguyễn Văn A): ")
patient_id = input("Nhập mã bệnh nhân (Ví dụ: BN001): ")
body_temperature_input = input("Nhập nhiệt độ cơ thể (Ví dụ: 37.5): ")
heart_rate_input = input("Nhập nhịp tim (Ví dụ: 80): ")
body_weight_input = input("Nhập cân nặng (Ví dụ: 65.5): ")

body_temperature = float(body_temperature_input)
heart_rate = int(heart_rate_input)
body_weight = float(body_weight_input)

print("\n===== PHIẾU KHÁM BỆNH =====")
print("Họ tên bệnh nhân:", patient_name)
print("Mã bệnh nhân:", patient_id)
print("Nhiệt độ:", body_temperature)
print("Nhịp tim:", heart_rate)
print("Cân nặng:", body_weight)

