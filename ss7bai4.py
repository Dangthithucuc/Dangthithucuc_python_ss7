# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# - INPUT/OUTPUT: Input: Số lượng phiếu (int), chuỗi thông tin phiếu đăng ký `Họ tên | Khóa học | Mã HV | Email` (str).
#                 Output: Thông báo lỗi bẫy dữ liệu hoặc Phiếu đăng ký đã chuẩn hóa kèm Mã xác nhận.
# - GIẢI PHÁP: + Dùng `if` chặn số lượng phiếu <= 0. Dùng vòng lặp `for` chạy theo số lượng phiếu hợp lệ.
#              + Dùng `.split("|")` tách 4 trường thông tin. Check `len() < 4` để bắt bẫy thiếu dữ liệu.
#              + Chuẩn hóa: `.strip()` xóa khoảng trắng; `.title()` cho Họ tên và Khóa học; `.upper()` cho Mã HV và Mã XN; `.lower()` cho Email.
#              + Bẫy dữ liệu: Dùng `'@' not in` kiểm tra email; dùng `len() < 5` kiểm tra độ dài Mã HV. Dùng `continue` để bỏ qua phiếu lỗi.
# - LUỒNG CHƯƠNG TRÌNH: Nhập số lượng phiếu -> Kiểm tra hợp lệ (<=0 thì dừng) -> Vòng lặp chạy qua từng phiếu:
#   Nhập chuỗi phiếu -> Tách chuỗi theo '|' -> Check đủ 4 phần (Sai -> `continue`) -> Xóa khoảng trắng & chuẩn hóa chữ -> 
#   Check Email có '@' (Sai -> `continue`) -> Check Mã HV dài >= 5 (Sai -> `continue`) -> Tạo mã xác nhận -> In kết quả chuẩn hóa.


# (2) TRIỂN KHAI CODE


num_tickets_str = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()
num_tickets = int(num_tickets_str)

# BẪY 1: Kiểm tra số lượng phiếu đăng ký không hợp lệ
if num_tickets <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    for i in range(num_tickets):
        print(f"\n--- Nhập thông tin cho phiếu thứ {i + 1} ---")
        ticket_raw = input("Nhập chuỗi đăng ký: ")
        
        parts = ticket_raw.split("|")
        
        # BẪY 2: Chuỗi nhập không đủ 4 phần dữ liệu
        if len(parts) < 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue  
        raw_name = parts[0].strip()
        raw_course = parts[1].strip()
        raw_student_id = parts[2].strip()
        raw_email = parts[3].strip()
        
        student_name = raw_name.title()       # Viết hoa chữ cái đầu mỗi từ
        course_name = raw_course.title()      # Viết hoa chữ cái đầu mỗi từ
        student_id = raw_student_id.upper()   # Viết hoa toàn bộ mã học viên
        email = raw_email.lower()             # Viết thường toàn bộ email
        
        # BẪY 3: Email không chứa ký tự @
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue  
        # BẪY 4: Mã học viên quá ngắn (nhỏ hơn 5 ký tự)
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue  
        course_upper = course_name.upper()                      # Chuyển tên khóa học thành chữ hoa
        course_formatted = course_upper.replace(" ", "-")       # Thay khoảng trắng bằng dấu "-"
        confirmation_code = f"{student_id}_{course_formatted}"   # Ghép mã bằng f-string
        
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_id)
        print("Email:", email)
        print("Mã xác nhận:", confirmation_code)