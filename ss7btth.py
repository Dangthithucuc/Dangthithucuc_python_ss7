raw_input = "   nGuyen vaN aN  ;  2004   "

choice = 0

while choice != 4:
    print('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
''')

    choice = int(input("Nhập lựa chọn: "))

    match choice:
        case 1:
            print(raw_input)

        case 2:
            data = raw_input.strip()
            data = data.split(";")

            name_raw_input = data[0].strip()
            year_raw_input = data[1].strip()

            name_raw_input = name_raw_input.lower()
            name_raw_input = name_raw_input.title()

            year_raw_input = int(year_raw_input)
            age_raw_output = 2026 - year_raw_input

            print(f"Họ và tên: {name_raw_input}")
            print(f"Tuổi hiện tại: {age_raw_output} tuổi")

        case 3:
            data = raw_input.strip()
            data = data.split(";")

            name_raw_input = data[0].strip().lower().title()
            year_raw_input = int(data[1].strip())

            name_split = name_raw_input.split()

            name_a = name_split[0]
            name_b = name_split[1]
            name_c = name_split[2]

            email = name_a[0] + name_b[0] + name_c + "@company.com"
            you_id = name_c.upper() + str(year_raw_input)[2:4]

            print(f"Email: {email.lower()}")
            print(f"Mã ID: {you_id}")
        case 4:
            break
        case _:
            print("Nhập lại")