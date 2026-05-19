from datetime import datetime

name = input("Nhập tên bệnh nhân: ")
year_of_birth = int(input("Nhập năm sinh: "))
day_of_cure = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
examination_costs = float(input("Nhập chi phí khám: "))

if name == "":
    print("Lỗi! Tên không được để trống")
    exit()
if year_of_birth < 1900 or year_of_birth > datetime.now().year:
    print("Lỗi! Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)")
    exit()
if day_of_cure < 0:
    print("Lỗi! Số ngày bị bệnh ≥ 0")
    exit()
if temperature < 30 or temperature > 45:
    print("Lỗi! Nhiệt độ nằm trong khoảng 30 → 45°C")
    exit()
if examination_costs < 0:
    print("Lỗi! Chi phí khám > 0")
    exit()

age = datetime.now().year - year_of_birth
surcharge = examination_costs * 0.1
total = examination_costs + surcharge

if temperature > 38 and day_of_cure > 3:
    status = "Nguy hiểm"
elif temperature > 38:
    status = "Sốt cao"
elif temperature > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"

if status == "Nguy hiểm":
    if age > 60:
        level = "Cấp cứu"
    else:
        level = "Ưu tiên cao"
else:
    level = "Bình thường"

standard = "Cao" if total > 500000 else "Thấp"

print("--- KẾT QUẢ ---")
print(f"Tên: {name}")
print(f"Tuổi: {age}")
print(f"Nhiệt độ: {temperature} °C")
print(f"Số ngày bệnh: {day_of_cure}")
print()
print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {level}")
print()
print(f"Tổng chi phí: {total}")
print(f"Mức chi phí: {standard}")