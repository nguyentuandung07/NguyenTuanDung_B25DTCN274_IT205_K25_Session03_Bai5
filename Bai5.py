print("KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
print("Chào mừng Quản lý. Mời nhập thông tin nhân viên theo hướng dẫn.")

while True:
    print("\n[Nhập thông tin nhân viên]")

    while True:
        employee_id = input("1. Enter Employee ID (VD: DEV01): ").strip()
        if employee_id:
            break
        print("[!] LỖI: Không được để trống. Vui lòng nhập lại!")

    while True:
        employee_name = input("2. Enter Full Name (VD: Nguyen Van A): ").strip()
        if employee_name:
            break
        print("[!] LỖI: Không được để trống. Vui lòng nhập lại!")

    while True:
        position_title = input("3. Enter Position Title (VD: Software Engineer): ").strip()
        if position_title:
            break
        print("[!] LỖI: Không được để trống. Vui lòng nhập lại!")

    while True:
        department = input("4. Enter Department (VD: IT): ").strip()
        if department:
            break
        print("[!] LỖI: Không được để trống. Vui lòng nhập lại!")

    while True:
        raw_salary = input("5. Enter current Salary in VND (Number > 0): ").strip()
        if not raw_salary:
            print("[!] LỖI: Vui lòng nhập một số nguyên dương.")
            continue
        try:
            current_salary = int(raw_salary)
            if current_salary > 0:
                break
            print("[!] LỖI: Giá trị phải lớn hơn 0. Vui lòng nhập lại!")
        except ValueError:
            print("[!] LỖI: Giá trị không hợp lệ. Nhập số nguyên dương.")

    while True:
        raw_score = input("6. Enter Performance Score (1.0 to 5.0): ").strip()
        if not raw_score:
            print("[!] LỖI: Vui lòng nhập điểm từ 1.0 đến 5.0.")
            continue
        try:
            performance_score = float(raw_score)
            if 1.0 <= performance_score <= 5.0:
                break
            print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0! Vui lòng nhập lại!")
        except ValueError:
            print("[!] LỖI: Giá trị không hợp lệ. Nhập số thập phân như 4.8.")

    while True:
        raw_experience = input("7. Enter Year of Experience (Integer >= 0): ").strip()
        if not raw_experience:
            print("[!] LỖI: Vui lòng nhập một số nguyên không âm.")
            continue
        try:
            experience_years = int(raw_experience)
            if experience_years >= 0:
                break
            print("[!] LỖI: Giá trị phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
        except ValueError:
            print("[!] LỖI: Giá trị không hợp lệ. Nhập số nguyên.")

    print("\nE-PROFILE CẬP NHẬT")
    print(f"\nID: {employee_id}")
    print(f"Name: {employee_name}")
    print(f"Position: {position_title}")
    print(f"Department: {department}")
    print(f"- Salary: {current_salary} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    experience_label = "years" if experience_years != 1 else "year"
    print(f"Experience: {experience_years} {experience_label}")

    print("\nIT SYSTEM LOG")
    variables = [
        ("employee_id", employee_id),
        ("employee_name", employee_name),
        ("position_title", position_title),
        ("department", department),
        ("current_salary", current_salary),
        ("performance_score", performance_score),
        ("experience_years", experience_years),
    ]
    for name, value in variables:
        print(f"{name}: {type(value)}")

    while True:
        continue_input = input("\nDo you want to enter another employee? (y/n): ").strip().lower()
        if continue_input in ("y", "n"):
            break
        print("[!] LỖI: Vui lòng nhập 'y' hoặc 'n'.")

    if continue_input == "n":
        print("\nĐang tắt Kiosk ... Tạm biệt!")
        break
