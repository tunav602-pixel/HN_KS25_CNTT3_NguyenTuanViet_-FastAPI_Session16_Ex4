from fastapi import FastAPI, Depends
from database import Base, get_db, engine
from sqlalchemy.orm import Session
from sqlalchemy import text
import models


Base.metadata.create_all(bind = engine)

app = FastAPI()

@app.get("/test")
def get_connect_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "message": "Thành công"
    }

@app.get("/students")
def get_students(id: int, db: Session = Depends(get_db)):
    course = db.query(models.CourseModel).filter(models.CourseModel.id == id).first()

    if not course:
        return None
    return {
        "message": "Thông tin môn học:",
        "course_id": course.id,
        "course_name": course.name,
        "students": [
            {
                'id': student.id,
                "name": student.full_name,
                "email": student.email
            }
            for student in course.students
        ]
    }

"""
--- PHẦN 1: PHÂN TÍCH VÀ ĐỀ XUẤT ĐA GIẢI PHÁP CẤU HÌNH ---

6.1. Phân tích truy xuất quan hệ
- Khóa ngoại (ForeignKey): Đóng vai trò duy trì tính toàn vẹn tham chiếu. 
  Chúng bắt buộc phải đặt ở bảng trung gian Enrollment. Vì nếu đặt ở Student 
  hoặc Course, ta chỉ lưu được 1 giá trị, phá vỡ bản chất của quan hệ N-N.
- Tham số back_populates: KHÔNG bắt buộc phải giống tên bảng trong CSDL. 
  Bản chất của nó là chuỗi chứa "tên biến relationship" ở Model đối diện, 
  giúp SQLAlchemy tự động đồng bộ dữ liệu hai chiều ở tầng bộ nhớ (ORM).

6.2. Đề xuất hai giải pháp cấu hình Model
- Giải pháp 1 (Dùng secondary): Cấu hình thuộc tính relationship trực tiếp 
  giữa Student và Course, truyền tên bảng trung gian vào tham số `secondary`.
- Giải pháp 2 (Hai quan hệ 1-N): Không dùng secondary. Tạo relationship từ 
  Student -> Enrollment và Course -> Enrollment. Khi cần lấy sinh viên, 
  phải dùng vòng lặp qua danh sách đăng ký.

--- PHẦN 2: SO SÁNH VÀ LỰA CHỌN CẤU HÌNH ---

6.3. Bảng so sánh
- Độ ngắn gọn code: Giải pháp 1 rất tinh giản; Giải pháp 2 dài dòng hơn.
- Cách truy xuất: GP1 gọi trực tiếp (course.students); GP2 dùng vòng lặp.
- Độ phức tạp đọc hiểu: GP1 ẩn bảng trung gian nên hơi trừu tượng với người mới; 
  GP2 map đúng cấu trúc vật lý nên dễ hình dung hơn.
=> Kết luận: Giải pháp 1 code ngắn gọn hơn và luôn được khuyến khích sử dụng 
   khi cấu hình bảng trung gian N-N thuần túy.

6.4. Lựa chọn giải pháp
- Lựa chọn: Giải pháp 1 (Sử dụng tham số secondary).
- Lý do: Đáp ứng chính xác yêu cầu của đề bài (từ đối tượng Course gọi 
  course.students nhận về thẳng danh sách hoặc mảng rỗng). Loại bỏ hoàn toàn 
  vòng lặp lồng ghép giúp code tối ưu và dễ bảo trì hơn.
"""

