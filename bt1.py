# Trace luồng xử lý khi gọi /getStudents
# Người dùng gửi yêu cầu GET /getStudents.
# FastAPI tìm endpoint /getStudents.
# Hàm get_students() được gọi.
# Hàm nối chuỗi "Danh sach sinh vien: " với danh sách students.
# FastAPI trả kết quả về cho client.
# Kết quả trả về:
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

# Vì sao FastAPI không nên trả về string trong API JSON?
# Khó cho frontend hoặc ứng dụng khác xử lý dữ liệu.
# Không đúng chuẩn REST API vì API thường trả về JSON.
# Không thể dễ dàng lấy từng phần tử trong danh sách.

# Endpoint hiện tại:
# /getStudents
# Chưa đúng vì:
# Dùng camelCase (getStudents).
# Có từ get trong URL, trong khi phương thức GET đã thể hiện hành động.

from fastapi import FastAPI

app = FastAPI()

students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students