#1 Phân tích lỗi
#Lỗi xảy ra do:
#In sai biến ra màn hình

#Nguyên nhân:
#Dùng sai tên biến trong print().

#2 Mã nguồn đã sửa
name = input("Nhập họ tên bệnh nhân: ")
age = int(input("Nhập tuổi: "))
symptom = input("Nhập triệu chứng lâm sàng: ")


print("\n===== PHIẾU KHÁM BỆNH =====")
print("Họ tên bệnh nhân:", name)
print("Tuổi:", age)
print("Triệu chứng:", symptom)