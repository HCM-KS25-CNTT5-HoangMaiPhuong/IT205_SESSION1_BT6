import random

name_patient = input("Nhập tên bệnh nhân:")
gender = input("Nhập giới tính:")
year_of_birth = int(input("Nhập năm sinh:"))
phone_number = input("Số điện thoại:")
email = input("Nhập email:")
symptom= input("Nhập triệu chứng ban đầu:")
expense = float(input("Nhập chi phí khám:"))
random_number = random.randint(100, 999)
patient_id = "BN" + str(year_of_birth) + str(random_number)


print("--- THẺ BỆNH NHÂN ---")
print("Mã bệnh nhân:",patient_id)
print(f"Tên:{name_patient} ({type(name_patient).__name__})")
print(f"Giới tính:{gender} ({type(gender).__name__})")
print(f"Năm sinh:{year_of_birth} ({type(year_of_birth).__name__})")
print(f"Số địên thoại:{phone_number} ({type(phone_number).__name__})")
print(f"Email:{email} ({type(email).__name__})")
print(f"Triệu chứng ban đầu:{symptom} ({type(symptom).__name__})")
print(f"Chi phí khám bệnh:{expense} ({type(expense).__name__}) VND")
