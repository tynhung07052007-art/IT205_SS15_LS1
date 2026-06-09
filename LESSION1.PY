inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    """
    Hàm nhập thêm hàng vào kho.
    Tham số:
        amount (int): số lượng sản phẩm muốn thêm.
    Giá trị trả về:
        None. Hàm cập nhật trực tiếp biến toàn cục inventory_stock.
    """
    global inventory_stock
    if amount <= 0:
        print("Lỗi: Dữ liệu nhập vào phải lớn hơn 0.")
        return
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def calculate_final_price(quantity, price):
    """
    Hàm tính toán tổng tiền cuối cùng của hóa đơn.
    Tham số:
        quantity (int): số lượng sản phẩm mua.
        price (float): đơn giá mỗi sản phẩm.
    Giá trị trả về:
        final_total (float): tổng tiền sau giảm giá và thuế VAT.
    """
    subtotal = quantity * price
    discount = 0.0

    if subtotal >= 1000:
        discount = subtotal * 0.10
        subtotal -= discount

    vat = subtotal * 0.08
    final_total = subtotal + vat

    # In chi tiết hóa đơn
    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${quantity * price:.1f}")
    if discount > 0:
        print(f"Giảm giá (10%): ${discount:.1f}")
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")

    return final_total

def process_sale(quantity, price):
    global inventory_stock, total_revenue

    if quantity <= 0 or price <= 0:
        print("Lỗi: Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return

    # Tính toán hóa đơn
    final_total = calculate_final_price(quantity, price)

    # Cập nhật kho và doanh thu
    inventory_stock -= quantity
    total_revenue += final_total

    print("Đã bán thành công!")

def print_report():
    """In báo cáo tổng quan về tồn kho và doanh thu."""
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def main():
    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        try:
            choice = int(choice)
        except ValueError:
            print("Lỗi: Vui lòng nhập số từ 1 đến 4.")
            continue

        if choice == 1:
            try:
                amount = int(input("--- NHẬP HÀNG ---\nNhập số lượng sản phẩm muốn thêm: "))
                add_stock(amount)
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")
        elif choice == 2:
            try:
                quantity = int(input("--- BÁN HÀNG ---\nNhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))
                process_sale(quantity, price)
            except ValueError:
                print("Lỗi: Vui lòng nhập số hợp lệ.")
        elif choice == 3:
            print_report()
        elif choice == 4:
            print("Đang lưu dữ liệu và thoát chương trình...")
            break
        else:
            print("Lỗi: Vui lòng chọn số từ 1 đến 4.")

# Chạy chương trình
if __name__ == "__main__":
    main()
