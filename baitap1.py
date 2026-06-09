inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Add products into inventory.

    Parameters:
        amount (int): Number of products to add.

    Returns:
        None
    """
    global inventory_stock

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    Check inventory before selling.

    Parameters:
        quantity (int): Quantity customer wants to buy.

    Returns:
        bool:
            True  -> enough stock
            False -> insufficient stock
    """
    global inventory_stock

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Calculate final invoice amount.

    Parameters:
        quantity (int): Quantity sold.
        price (float): Unit price.

    Returns:
        float: Final payment after discount and VAT.
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.10

    after_discount = subtotal - discount

    vat = after_discount * 0.08

    final_total = after_discount + vat

    return final_total


def print_report():
    """
    Display business summary report.

    Show current inventory stock
    and total accumulated revenue.
    """
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.2f}")
    print("--------------------------")


def input_positive_int(message):
    """
    Input positive integer.
    """
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập đúng định dạng số.")


def input_positive_float(message):
    """
    Input positive float.
    """
    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            return value

        except ValueError:
            print("Vui lòng nhập đúng định dạng số.")



def main():
    global inventory_stock
    global total_revenue

    while True:

        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":

            print("\n--- NHẬP HÀNG ---")

            amount = input_positive_int(
                "Nhập số lượng sản phẩm muốn thêm: "
            )

            add_stock(amount)

        elif choice == "2":

            print("\n--- BÁN HÀNG ---")

            quantity = input_positive_int(
                "Nhập số lượng mua: "
            )

            price = input_positive_float(
                "Nhập đơn giá ($): "
            )

            if not process_sale(quantity):
                continue

            subtotal = quantity * price

            discount = 0

            if subtotal >= 1000:
                discount = subtotal * 0.10

            after_discount = subtotal - discount

            vat = after_discount * 0.08

            final_total = calculate_final_price(
                quantity,
                price
            )

            inventory_stock -= quantity
            total_revenue += final_total

            print("\n-> Hóa đơn chi tiết:")
            print(
                f"Số lượng: {quantity} | "
                f"Đơn giá: ${price}"
            )
            print(f"Tạm tính: ${subtotal}")
            print(f"Giảm giá (10%): ${discount}")
            print(f"Thuế VAT (8%): ${vat}")
            print(f"Tổng thanh toán: ${final_total}")
            print("Đã bán thành công!")

        elif choice == "3":

            print_report()

        elif choice == "4":

            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        else:

            print("Lựa chọn không hợp lệ.")


main()