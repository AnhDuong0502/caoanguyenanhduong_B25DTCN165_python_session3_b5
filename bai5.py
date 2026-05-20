print("====================================================")
print("      KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
print("====================================================")

while True:
    print('[Nhập thông tin nhân viên]')

    while True:
        employee_id = input('Enter Employee ID: ')
        if employee_id.strip() != '':
            break
        print(" Mã nhân viên không được để trống!")

    while True:
        full_name = input('Enter Full Name: ')
        if full_name.strip() != '':
            break
        print(" Họ và tên không được để trống!")

    while True:
        try:
            salary = int(input('Enter current salary (Number>0): '))
            if salary > 0:
                break
            else:
                print("⚠ Lương phải > 0!")
        except ValueError:
            print(" Vui lòng nhập số hợp lệ!")

    while True:
        try:
            performance = float(input('Enter Performance Score (1.0 to 5.0): '))
            if 1.0 <= performance <= 5.0:
                break
            else:
                print("⚠ Điểm KPI phải từ 1.0 đến 5.0!")
        except ValueError:
            print("⚠ Vui lòng nhập số hợp lệ!")

    while True:
        try:
            year = int(input('Enter year Experience (Integer >= 0): '))
            if year >= 0:
                break
            else:
                print("⚠ Số năm kinh nghiệm phải >= 0!")
        except ValueError:
            print("⚠ Vui lòng nhập số hợp lệ!")


    print("\n====================================================")
    print("               HỒ SƠ NHÂN SỰ ĐIỆN TỬ")
    print("====================================================")

    print(f"Mã nhân viên      : {employee_id}")
    print(f"Họ và tên         : {full_name}")
    print(f"Lương             : {salary} VND")
    print(f"Điểm KPI          : {performance} / 5.0")
    print(f"Số năm kinh nghiệm: {year} năm")

    print("\n====================================================")
    print("                 IT SYSTEM LOG")
    print("====================================================")

    print(f"employee_id       | {type(employee_id)}")
    print(f"full_name         | {type(full_name)}")
    print(f"salary            | {type(salary)}")
    print(f"performance       | {type(performance)}")
    print(f"year_experience   | {type(year)}")

    print("\n----------------------------------------------------")

 
    while True:
        choice = input("Bạn có muốn nhập nhân viên khác không? (y/n): ").strip().lower()

        if choice == 'y':
            break
        elif choice == 'n':
            print("Đang tắt Kiosk... Tạm biệt!")
            exit()
        else:
            print("Vui lòng nhập y hoặc n!")