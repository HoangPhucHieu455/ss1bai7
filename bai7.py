

# Nhập thông tin bệnh nhân
patient_name = input("Nhập tên bệnh nhân (Ví dụ: Nguyễn Văn A): ").strip()
gender = input("Nhập giới tính (Ví dụ: Nam/Nữ): ").strip()
birth_year = int(input("Nhập năm sinh (Ví dụ: 1990): "))
phone_number = input("Nhập số điện thoại (Ví dụ: 0912345678): ").strip()
email = input("Nhập email (Ví dụ: abc@gmail.com): ").strip()
symptom = input("Nhập triệu chứng ban đầu (Ví dụ: Ho, sốt): ").strip()
exam_fee = float(input("Nhập chi phí khám (VNĐ, Ví dụ: 300000): "))


# Hiển thị thẻ bệnh nhân
print("\n===== 🏥 THẺ BỆNH NHÂN =====")
print("Mã bệnh nhân:", patient_id)
print("Tên bệnh nhân:", patient_name)
print("Giới tính:", gender)
print("Năm sinh:", birth_year)
print("Số điện thoại:", phone_number)
print("Email:", email)
print("Triệu chứng ban đầu:", symptom)
print("Chi phí khám:", f"{exam_fee:,.0f} VNĐ")

# Hiển thị log hệ thống (kiểu dữ liệu)
print("\n===== 🖥️ LOG HỆ THỐNG =====")
print("patient_id:", type(patient_id))
print("patient_name:", type(patient_name))
print("gender:", type(gender))
print("birth_year:", type(birth_year))
print("phone_number:", type(phone_number))
print("email:", type(email))
print("symptom:", type(symptom))
print("exam_fee:", type(exam_fee))
