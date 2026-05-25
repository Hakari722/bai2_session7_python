# strip() không làm thay đổi trực tiếp chuỗi gốc
# transaction.strip()
# Dữ liệu phân tách bằng "|" chứ không phải "-"
# Nếu split("-") thì "PYTHON-01" sẽ bị tách sai
# parts = transaction.split("-")
# Chưa strip() nên còn khoảng trắng
# student_name = parts[0].title()
# Chưa strip() dữ liệu
# course_code = parts[1]
# amount đang là chuỗi
# Không thể format tiền đúng nếu chưa đổi sang int
# amount = parts[2]
# Chưa strip() nên còn khoảng trắng
# status = parts[3].upper()

#code sửa lại

transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()
formatted_amount = f"{amount:,}"
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount, "VND")
print("Trạng thái:", status)