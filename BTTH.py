patient_name = input("Nhap ten benh nhan: ")
birth_year = int(input("Nhap nam sinh: "))
days_sick = int(input("Nhap so ngay bi benh: "))
temperature = float(input("Nhap nhiet do co the (oC): "))
consultation_fee = float(input("Nhap chi phi kham: "))

is_valid = True

if patient_name == "":
    print("Ten khong duoc de trong")
    is_valid = False
elif birth_year < 1900 or birth_year > 2026:
    print("Nam sinh khong hop le")
    is_valid = False
elif days_sick < 0:
    print("So ngay benh khong hop le")
    is_valid = False
elif temperature < 30 or temperature > 45:
    print("Nhiet do khong hop le")
    is_valid = False
elif consultation_fee <= 0:
    print("Chi phi kham khong hop le")
    is_valid = False

if is_valid:
    age = 2026 - birth_year
    total_fee = consultation_fee + (consultation_fee * 0.10)

    if temperature > 38 and days_sick > 3:
        health_status = "Nguy hiem"
    elif temperature > 38:
        health_status = "Sot cao"
    elif temperature > 37.5:
        health_status = "Sot nhe"
    else:
        health_status = "Binh thuong"

    if health_status == "Nguy hiem":
        if age > 60:
            priority = "Cap cuu"
        else:
            priority = "Uu tien cao"
    else:
        priority = "Binh thuong"

    cost_level = "Cao" if total_fee > 500000 else "Thap"

    print("\n--- KET QUA ---")
    print(f"Ten: {patient_name}")
    print(f"Tuoi: {age}")
    print(f"Nhiet do: {temperature} oC")
    print(f"So ngay benh: {days_sick}\n")
    print(f"Tinh trang: {health_status}")
    print(f"Muc do uu tien: {priority}\n")
    print(f"Tong chi phi: {total_fee} VND")
    print(f"Muc chi phi: {cost_level}")