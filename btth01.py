# PHÂN TÍCH VÀ THIẾT KẾ 
# Input:
# Chọn chức năng từ menu
# Số lượng nhập kho
# Số lượng bán và đơn giá sản phẩm
# Output:
# Cập nhật tồn kho
# Hóa đơn bán hàng
# Báo cáo doanh thu và tồn kho
# Global: inventory_stock, total_revenue
# Functions:
# add_stock(): nhập thêm hàng
# process_sale(): kiểm tra kho
# calculate_final_price(): tính tiền đơn hàng
# print_report(): báo cáo
# main(): menu chương trình

# TRIỂN KHAI CODE
inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}"
        )
        return False
    return True

def calculate_final_price(quantity, price):
    """
    Tính tiền cuối cùng sau giảm giá và VAT
    Returns:
        subtotal, discount, vat, final_total
    """
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
    return subtotal, discount, vat, final_total

def print_report():
    """
    Hiển thị tồn kho và tổng doanh thu
    """
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

def main():
    global inventory_stock
    global total_revenue

    while True:
        print("""========== TECHSTORE MANAGEMENT SYSTEM ==========
        1. Nhập thêm hàng vào kho
        2. Bán hàng (Tính toán hóa đơn)
        3. Xem báo cáo tổng quan
        4. Thoát chương trình
        =================================================""")
        
        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                print("--- NHẬP HÀNG ---")
                amount = input("Nhập số lượng sản phẩm muốn thêm: ")
                if not amount.isdigit():
                    print("Vui lòng nhập đúng dữ liệu số")
                    continue
                amount = int(amount)
                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0")
                    continue
                add_stock(amount)

            case "2":
                print("--- BÁN HÀNG ---")
                quantity = input("Nhập số lượng mua: ")
                price = input("Nhập đơn giá ($): ")
                if not quantity.isdigit():
                    print("Vui lòng nhập đúng dữ liệu số")
                    continue
                if not price.isdigit():
                    print("Vui lòng nhập đúng dữ liệu số")
                    continue
                quantity = int(quantity)
                price = float(price)
                if quantity <= 0 or price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0")
                    continue
                if not process_sale(quantity):
                    continue
                subtotal, discount, vat, final_total = calculate_final_price(quantity, price)
                inventory_stock -= quantity
                total_revenue += final_total
                print("-> Hóa đơn chi tiết:")
                print(f"Số lượng: {quantity} | Đơn giá: ${price}")
                print(f"Tạm tính: ${subtotal}")
                print(f"Giảm giá (10%): ${discount}")
                print(f"Thuế VAT (8%): ${vat}")
                print(f"Tổng thanh toán: ${final_total}")
                print("Đã bán thành công!")

            case "3":
                print_report()

            case "4":
                print("Đang lưu dữ liệu...")
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ")
main()