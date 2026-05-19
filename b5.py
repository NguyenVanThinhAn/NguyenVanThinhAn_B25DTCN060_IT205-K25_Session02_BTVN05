fullname = input("Nhập họ tên bệnh nhân: ")
age = int(input("Nhạp tuổi của bệnh nhân: "))
sp_o2 = float(input("Nhập nồng độ oxy trong máu(%): "))
heart_rhythm = float(input("Nhập nhịp tim/phút"))
health_insurance = True if input("Bệnh nhân có bảo hiểm y tế không(yes/no): ").upper() == "YES" else False
result = None
price = 500000

while not bool(fullname.strip()) or len(fullname) > 150:
    fullname = input("Nhập lại tên bệnh nhân:")

while age < 0 or age > 125:
    print("Age out of range")
    age = int(input("Nhập lại tuổi bệnh nhân:"))

while sp_o2 < 0 or sp_o2 > 100:
    print("sp_o2 out of range")
    sp_o2 = float(input("Nhập lại nồng độ oxy trong máu(%): "))

while heart_rhythm < 0 or heart_rhythm > 100000:
    print("heart_rhythm out of range")
    heart_rhythm = float(input("Nhập lại nhịp tim/phút"))

if sp_o2 < 90 or heart_rhythm > 120:
    result = "Báo động ĐỎ (Cấp cứu khẩn)"
elif (sp_o2 >= 90 and sp_o2 <= 95) or (heart_rhythm >= 100 and heart_rhythm <= 120):
    result = "Báo động VÀNG (Theo dõi sát)"
else:
    result = "XANH (Khám thường)"

if age < 6 or age >= 80:
    price = 0
elif health_insurance:
    price = price * 0.5

print(result,price)