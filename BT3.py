# Các key hiện có: employee_id, full_name, department, status.

# Lỗi employee[0]: Bị lỗi KeyError vì Dictionary trong Python truy xuất phần tử bằng key, không dùng số chỉ mục (index) như List.

# Lệnh đúng để lấy mã nhân viên: employee["employee_id"]

# Lỗi employee["name"]: Bị lỗi vì key "name" không tồn tại trong dictionary (key đúng phải là "full_name").

# Lỗi cập nhật sai key (employee["employee_status"] = "official"): Dòng này không cập nhật key cũ mà vô tình tạo thêm một key mới tên là "employee_status". Key chính xác cần ghi đè là "status".

# Lỗi .append(): Dictionary không có phương thức .append() (đây là phương thức của List).

# Lệnh đúng để thêm lương cơ bản: employee["base_salary"] = 15000000

# Lỗi del employee["team"]: Bị lỗi vì key "team" không tồn tại. Key cần xóa theo yêu cầu là "department".

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# 1. Lấy mã nhân viên (Dùng key đúng)
employee_id = employee["employee_id"]

# 2. Lấy họ tên nhân viên (Dùng key đúng)
full_name = employee["full_name"]

# 3. Cập nhật trạng thái nhân viên (Ghi đè vào key status)
employee["status"] = "official"

# 4. Thêm lương cơ bản (Gán trực tiếp bằng key mới)
employee["base_salary"] = 15000000

# 5. Xóa thông tin phòng ban (Dùng del với key department)
del employee["department"]

# Hiển thị kết quả
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)