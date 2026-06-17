# Hệ thống quản lý hóa đơn Rikkei Coffee (Đã sửa lỗi)
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute) - Áp dụng chung cho toàn hệ thống
    vat_rate = 0.10  

    def __init__(self, table_number):
        self.table_number = table_number
        # Khắc phục 1: Sử dụng private attribute để bảo mật dữ liệu
        self.__total_amount = 0  

    # Khắc phục 2: Tạo property (getter) để chỉ cho phép đọc, không cho gán đè
    @property
    def total_amount(self):
        return self.__total_amount

    # Phương thức thêm món ăn (Kiểm soát đầu vào)
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền (Sử dụng trực tiếp private attribute hoặc property đều được)
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * self.vat_rate)

    # Khắc phục 3: Dùng classmethod để thay đổi thuộc tính lớp, đồng bộ cho mọi hóa đơn
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


# --- KỊCH BẢN KIỂM THỬ ---

# Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000) # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000) # Bàn 2 gọi Trà đào

# 1. Nhân viên gian lận thử gán đè tổng tiền của Bàn 1 về 0
try:
    order_table1.total_amount = 0
except AttributeError as e:
    print(f"[BẢO MẬT] Ngăn chặn thành công hành vi sửa hóa đơn: {e}")

CoffeeOrder.update_vat_rate(0.08)

print(f"\nTổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")