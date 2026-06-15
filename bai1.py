# Bảo mật hóa đơn (Nguyên lý Đóng gói): Thêm __ trước total_amount để giấu kín biến này khỏi sự can thiệp từ bên ngoài. Sau đó, dùng @property tạo ra một "cửa sổ" chỉ cho phép xem tổng tiền chứ không cho phép sửa, chặn đứng hành vi gian lận.
# Đồng bộ VAT (Class Method): Dùng @classmethod và tham số cls để cập nhật biến vat_rate trên phạm vi toàn bộ hệ thống (Class), thay vì dùng self làm lệch thuế của từng bàn riêng lẻ (Instance). Khi hệ thống đổi thuế, tất cả các bàn sẽ tự động đồng bộ theo.

# Hệ thống quản lý hóa đơn Rikkei Coffee (Đã sửa lỗi)
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        # Đã vá lỗi 1: Che giấu thuộc tính (Name Mangling) để bảo mật
        self.__total_amount = 0  

    # Sử dụng @property để cho phép lấy số dư an toàn (chỉ đọc)
    @property
    def total_amount(self):
        return self.__total_amount

    # Phương thức thêm tiền món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền khách phải trả (đã cộng VAT)
    def calculate_final_bill(self):
        # Sử dụng thuộc tính lớp (CoffeeOrder.vat_rate) để tính toán chuẩn xác
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

    # Đã vá lỗi 2: Dùng Class Method để đồng bộ thuế VAT cho toàn bộ hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


# --- KỊCH BẢN KIỂM CHỨNG LỖI ĐÃ ĐƯỢC VÁ ---

# Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000) # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000) # Bàn 2 gọi Trà đào

# 1. Nhân viên gian lận cố tình sửa tổng tiền bàn 1
try:
    order_table1.total_amount = 0 # Cố tình gán đè thuộc tính property
except AttributeError as e:
    print(f"[Bảo vệ hệ thống] - Ngăn chặn hành vi can thiệp trái phép. Lỗi: {e}\n")

# (Kể cả khi nhân viên cố gắng dùng: order_table1.__total_amount = 0 
# thì Name Mangling của Python cũng đã biến tên thực tế thành _CoffeeOrder__total_amount. 
# Hệ thống vẫn an toàn)

# 2. Quản lý chi nhánh cập nhật thuế VAT xuống 8% (0.08) cho hệ thống
CoffeeOrder.update_vat_rate(0.08) 

# --- IN KẾT QUẢ ---
print(f"Tổng tiền Bàn 1 (trước VAT): {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT 8%): {order_table1.calculate_final_bill()} VNĐ")
print("-" * 30)
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")