# * Phần 1: Phân tích lỗi

# ? 1. Dictionary employee ban đầu gồm những key nào?
# => Dictionary employee gồm 4 key:
# "employee_id", "full_name", "department", "status"

# ? 2. Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# => vì dictionary truy cập bằng key chứ không truy cập bằng index như list

# ? 3. Dictionary có truy cập phần tử bằng index giống list không?
# => dictionary không truy cập bằng index giống list, dictionary truy cập bằng key

# ? 4. Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# => employee_id = employee["employee_id"]

# ? 5. Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
# => vì dictionary không có key "name"

# ? 6. Key đúng để lấy họ tên nhân viên là gì?
# => key đúng là "full_name"

# ? 7. Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
# => vì "employee_status" không tồn tại
# => dòng này tạo key mới thay vì cập nhật key cũ

# ? 8. Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# => cần dùng key "status"
# employee["status"] = "official"

# ? 9. Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
# vì append() chỉ dùng cho list, ko dùng cho dictionary

# ? 10. Dictionary có phương thức append() không?
# => dictionary không có append()

# ? 11. Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
# => employee["base_salary"] = 15000000

# ? 12. Vì sao dòng sau gây lỗi?
# del employee["team"]
# => vì dictionary không có key "team"

# ? 13. Muốn xóa thông tin phòng ban, cần dùng key nào?
# => cần dùng key "department"


# * Phần 2: Sửa lỗi

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

# Hiển thị kết quả
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)