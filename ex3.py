#1 Phân tích lỗi
# lỗi do :
# input() luôn trả về dữ liệu kiểu str
# Nguyên nhân lỗi:
# Chưa ép kiểu dữ liệu sang float
# Nên giá trị 65.5 vẫn được lưu dưới dạng chuỗi.

#2 Mã nguồn đã sửa
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")

name_patient = input("Nhập tên bệnh nhân: ")   
weight = float(input("Nhập cân nặng: "))      

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)

print("CẢNH BÁO - kiểu dữ liệu cân nặng:", type(weight))