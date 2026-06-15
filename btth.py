from tabulate import tabulate 

class Drink:
    def __init__(self, code, name, price):
        self.code = code.strip().upper()
        self.name = name.strip()
        self.__price = price          # Thuộc tính private, không thể truy cập trực tiếp từ ngoài
        self.is_available = True      # Trạng thái mặc định là Đang bán

    # Getter sử dụng decorator @property để lấy giá bán an toàn từ bên ngoài
    @property
    def price(self):
        return self.__price

    # Setter để cập nhật giá bán (nếu sau này cần mở rộng hệ thống, có kiểm tra tính hợp lệ)
    @price.setter
    def price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print("Lỗi: Giá bán phải lớn hơn 0!")

    # Method đảo ngược trạng thái kinh doanh của món ăn
    def toggle_available(self):
        self.is_available = not self.is_available


def view_menu(menu):
    print("\n" + "="*15 + " DANH SÁCH ĐỒ UỐNG " + "="*15)
    if not menu:
        print("Thực đơn hiện tại đang trống!")
        return
        
    table_data = []
    for drink in menu:
        # Sử dụng thuộc tính qua decorator @property (drink.price thay vì drink.__price)
        status = "Đang bán" if drink.is_available else "Ngừng bán"
        table_data.append([drink.code, drink.name, f"{drink.price:,} VNĐ", status])
        
    headers = ["Mã món", "Tên món", "Giá bán", "Trạng thái"]
    print(tabulate(table_data, headers=headers, tablefmt="grid", stralign="left"))
    print("=" * 49)


def add_drink(menu):
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")
    code = input("Nhập mã món: ").strip().upper()
    
    # Điều kiện 1: Kiểm tra mã món không được trùng
    for drink in menu:
        if drink.code == code:
            print("Lỗi: Mã món đã tồn tại trong hệ thống!")
            return
            
    name = input("Nhập tên món: ").strip()
    
    # Xử lý nhập giá bán và bẫy lỗi ép kiểu số
    try:
        price = int(input("Nhập giá bán: ").strip())
    except ValueError:
        print("Lỗi: Giá bán phải là một số nguyên hợp lệ!")
        return
        
    # Điều kiện 2: Giá bán phải lớn hơn 0
    if price <= 0:
        print("Lỗi: Giá bán không hợp lệ (Phải lớn hơn 0)!")
        return
        
    # Tạo Object mới từ Class Drink và thêm vào list menu
    new_drink = Drink(code, name, price)
    menu.append(new_drink)
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")


def update_status(menu):
    print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
    code = input("Nhập mã món cần cập nhật: ").strip().upper()
    
    # Tìm kiếm món trong danh sách bằng Object Attribute
    for drink in menu:
        if drink.code == code:
            # Gọi phương thức nội tại của object để tự thay đổi trạng thái của nó
            drink.toggle_available()
            current_status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái món {drink.code}.")
            print(f"Trạng thái hiện tại: {current_status}")
            return
            
    print("Lỗi: Không tìm thấy món có mã này!")


def main():
    # Khởi tạo Mock Data mẫu (Danh sách các Object Drink)
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            view_menu(menu)
        elif choice == "2":
            add_drink(menu)
        elif choice == "3":
            update_status(menu)
        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main()