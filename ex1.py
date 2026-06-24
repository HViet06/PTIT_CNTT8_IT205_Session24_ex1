"""
Câu 1
Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đã vi phạm tính đóng gói (Encapsulation) trong OOP. 
Do total_amount là thuộc tính public nên có thể bị truy cập và thay đổi tự do, gây mất an toàn dữ liệu.
Câu 2
Để kích hoạt cơ chế Name Mangling và hạn chế truy cập trực tiếp từ bên ngoài, thuộc tính total_amount cần được đổi thành __total_amount.
Câu 3
Để cho phép các phần khác của chương trình xem tổng tiền nhưng không được phép sửa, ta sử dụng Decorator @property.
Câu 4
Câu lệnh self.vat_rate = new_rate không thay đổi biến của lớp mà tạo ra một thuộc tính riêng cho đối tượng hiện tại. 
Vì vậy chỉ đối tượng đó được cập nhật VAT, các đối tượng khác vẫn giữ giá trị cũ.
Câu 5
Để cập nhật thuế VAT cho toàn bộ hóa đơn trong hệ thống, phương thức update_vat_rate cần được khai báo bằng @classmethod 
và thay tham số self bằng cls. Khi đó việc thay đổi vat_rate sẽ áp dụng cho tất cả đối tượng của lớp
"""

class CoffeeOrder:
    vat_rate = 0.10
    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0
    @property
    def total_amount(self):
        return self.__total_amount
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")
order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể chỉnh sửa trực tiếp tổng tiền hóa đơn!")
CoffeeOrder.update_vat_rate(0.08)
print("\n===== THÔNG TIN HÓA ĐƠN =====")
print(f"Bàn 1 - Tiền gốc: {order_table1.total_amount} VNĐ")
print(f"Bàn 1 - Sau VAT: {order_table1.calculate_final_bill()} VNĐ")
print(f"Bàn 2 - Tiền gốc: {order_table2.total_amount} VNĐ")
print(f"Bàn 2 - Sau VAT: {order_table2.calculate_final_bill()} VNĐ")
print(f"\nVAT Bàn 1: {order_table1.vat_rate * 100}%")
print(f"VAT Bàn 2: {order_table2.vat_rate * 100}%")