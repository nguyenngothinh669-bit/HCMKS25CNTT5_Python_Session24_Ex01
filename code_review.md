# REMIND: PHÂN TÍCH LỖI THIẾT KẾ OOP & BẢO MẬT HỆ THỐNG POS

Tài liệu này ghi nhớ các lỗ hổng thiết kế nghiêm trọng trong mã nguồn cũ của class `CoffeeOrder` (Hệ thống Rikkei Coffee) và các giải pháp khắc phục chuẩn OOP trong Python.


## 1. Vi phạm tính Đóng gói (Encapsulation)
* **Hiện tượng:** Hệ thống cũ cho phép gán trực tiếp `order_table1.total_amount = 0` từ bên ngoài class.
* **Hệ quả:** Dữ liệu nội bộ của đối tượng không được bảo vệ, tạo cơ hội cho các hành vi gian lận (nhân viên có thể tự ý xóa sạch tiền trên hóa đơn để trục lợi).
* **Nguyên lý:** Tính đóng gói yêu cầu che giấu trạng thái nội bộ của đối tượng. Mọi sự thay đổi về dữ liệu phải thông qua các phương thức kiểm soát (như `add_item`), không được phép can thiệp trực tiếp từ bên ngoài.

## 2. Cơ chế Name Mangling (Che giấu thuộc tính)
* **Giải pháp:** Đổi tên thuộc tính từ `total_amount` thành `__total_amount` (thêm hai dấu gạch dưới `__` vào trước tên biến).
* **Bản chất:** Python sẽ kích hoạt cơ chế *Name Mangling*, tự động đổi tên thuộc tính này trong bộ nhớ thành `_CoffeeOrder__total_amount`. Điều này khiến các lời gọi trực tiếp từ bên ngoài bằng tên gốc bị vô hiệu hóa hoàn toàn.

## 3. Cấp quyền chỉ đọc với `@property` (Read-only Property)
* **Giải pháp:** Sử dụng Decorator `@property` phía trên một phương thức có tên trùng với thuộc tính muốn hiển thị.
* **Tác dụng:** Biến một phương thức thành một "thuộc tính ảo". Các thành phần bên ngoài hệ thống vẫn có thể xem được tổng tiền một cách tự nhiên (`print(order.total_amount)`), nhưng nếu cố tình thực hiện hành vi gán đè giá trị, Python sẽ lập tức chặn lại và ném ra lỗi `AttributeError`.

## 4. Sự nhầm lẫn giữa Biến Instance và Biến Class
* **Sai lầm cũ:** Dùng phương thức đối tượng (chứa tham số `self`) để thay đổi thuộc tính lớp: `self.vat_rate = new_rate`.
* **Bản chất hành vi:** Khi thực hiện dòng lệnh này, Python không hề chỉnh sửa biến chung của lớp (`Class Attribute`). Thay vào đó, nó tự động tạo ra một thuộc tính riêng của đối tượng (`Instance Attribute`) cũng mang tên `vat_rate` và che khuất biến lớp. Hệ quả là chỉ có đúng bàn đó được cập nhật thuế, còn các bàn khác trong hệ thống vẫn bị kẹt ở mức thuế cũ, gây sai lệch sổ sách.

## 5. Đồng bộ toàn hệ thống bằng `@classmethod`
* **Giải pháp:** Chuyển đổi hàm cập nhật thuế thành một phương thức lớp bằng Decorator `@classmethod`.
* **Cấu trúc:** Thay thế tham số đại diện cho đối tượng (`self`) bằng tham số đại diện cho toàn bộ lớp (`cls`).
* **Tác dụng:** Khi thực hiện `cls.vat_rate = new_rate`, thay đổi sẽ tác động trực tiếp vào thuộc tính của lớp. Nhờ đó, tất cả các hóa đơn đã mở hoặc sẽ mở trong toàn hệ thống đều ngay lập tức được đồng bộ theo mức thuế mới.

---
**GHI NHỚ CỐT LÕI KHI LẬP TRÌNH:** - **Bảo mật:** Luôn đặt dấu `__` cho các biến nhạy cảm liên quan đến tài chính, doanh thu hoặc thông tin bảo mật.
- **Thiết kế:** Chỉ sử dụng `@classmethod` khi logic xử lý cần tác động đến cấu hình chung của toàn bộ hệ thống hoặc dữ liệu dùng chung giữa tất cả các đối tượng, không phụ thuộc vào trạng thái riêng của bất kỳ thực thể nào.