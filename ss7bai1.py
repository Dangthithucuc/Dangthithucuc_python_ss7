# tại vì chuỗi trong python là bất biến nên kh đổi đc muốn đổi phải gán lại
student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = " student01@gmail.com "
student_name = student_name.title().strip()
student_code = student_code.upper().strip()
email = email.strip().lower()
print(f"Họ tên: {student_name}")
print(f"Mã học viên: {student_code}")
print(f"Email: {email}")
