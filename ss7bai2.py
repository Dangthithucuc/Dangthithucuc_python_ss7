# (1) PHÂN TÍCH :
# 1. transaction.strip(): Vô nghĩa vì String trong Python là bất biến (immutable), phải gán lại mới lưu kết quả.
# 2. Ký tự phân tách thực tế: Là dấu gạch đứng `|`, không phải dấu gạch ngang `-`.
# 3. transaction.split("-") sai vì: Dấu `-` là một phần của mã khóa học (`PYTHON-01`), không phải bộ phân tách cột.
# 4. Dữ liệu trong parts bị lệch: Mảng chỉ có 2 phần tử thay vì 4. Truy cập parts[2], parts[3] gây lỗi `IndexError` (sập app).
# 5. Cần .strip() lại từng phần vì: Sau khi split, khoảng trắng thừa ở hai đầu chữ vẫn còn (ví dụ: " paid "), làm bẩn dữ liệu.
# 6. Cần chuyển amount sang số vì: Kiểu chuỗi không thể định dạng dấu chấm hàng nghìn (`15.000.000`) và không thể cộng tổng doanh thu.

# (2) Sửa lỗi
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
status = parts[3].strip().upper()
amount = int(parts[2].strip()) 

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {amount:,.0f} VND") 
print("Trạng thái:", status)