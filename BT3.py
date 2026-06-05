# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# Input/Output
# Input:

# Lựa chọn menu (int: 1-5)
# Khi thêm/cập nhật/xóa:
# product_id: string (chuẩn hóa: .strip().upper())
# product_name: string
# price: integer > 0
# quantity: integer > 0


# Output:

# Menu chính
# Danh sách sản phẩm theo định dạng yêu cầu
# Thông báo thành công / lỗi theo từng edge case
# Dữ liệu sản phẩm được cập nhật trong product_list

# Giải pháp & Thuật toán

# Sử dụng list chứa các dictionary để lưu sản phẩm.
# Hàm chuẩn hóa mã: product_id.strip().upper()
# Sử dụng while True để tạo vòng lặp menu.
# Xử lý ngoại lệ (try-except) khi chuyển đổi số.
# Tìm sản phẩm qua vòng lặp hoặc list comprehension.

# Pseudocode chính:
# plaintextproduct_list = [3 sản phẩm ban đầu]

# while True:
#     hiển thị menu
#     choice = input()
    
#     if choice == 1: hiển_thị_danh_sách()
#     elif choice == 2: thêm_sản_phẩm_mới()
#     elif choice == 3: cập_nhật_sản_phẩm()
#     elif choice == 4: xóa_sản_phẩm()
#     elif choice == 5: thoát()
#     else: thông báo lựa chọn không hợp lệ

# HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


def normalize_id(product_id: str) -> str:
    """Chuẩn hóa mã sản phẩm: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa"""
    return product_id.strip().upper()


def find_product(product_id: str):
    """Tìm sản phẩm theo mã, trả về index và sản phẩm nếu tìm thấy"""
    pid = normalize_id(product_id)
    for index, product in enumerate(product_list):
        if product["product_id"] == pid:
            return index, product
    return None, None


def display_products():
    """Chức năng 1: Hiển thị danh sách sản phẩm"""
    print("\nDanh sách sản phẩm hiện tại:")
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return
    
    for i, product in enumerate(product_list, 1):
        print(f"{i}. Mã SP: {product['product_id']} | "
              f"Tên: {product['product_name']} | "
              f"Giá: {product['price']} | "
              f"Số lượng: {product['quantity']}")


def add_product():
    """Chức năng 2: Thêm sản phẩm mới"""
    print("\n--- Thêm sản phẩm mới ---")
    
    product_id = input("Nhập mã sản phẩm: ")
    product_id = normalize_id(product_id)
    
    # Kiểm tra mã trùng
    if find_product(product_id)[0] is not None:
        print("❌ Mã sản phẩm bị trùng!")
        return
    
    product_name = input("Nhập tên sản phẩm: ").strip()
    
    try:
        price = int(input("Nhập giá sản phẩm: "))
        quantity = int(input("Nhập số lượng sản phẩm: "))
        
        if price <= 0 or quantity <= 0:
            print("❌ Giá/Số lượng không hợp lệ (phải là số nguyên dương)!")
            return
    except ValueError:
        print("❌ Giá/Số lượng không hợp lệ (phải là số nguyên)!")
        return
    
    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }
    
    product_list.append(new_product)
    print("✅ Thêm sản phẩm thành công!")


def update_product():
    """Chức năng 3: Cập nhật thông tin sản phẩm"""
    print("\n--- Cập nhật thông tin sản phẩm ---")
    product_id = input("Nhập mã sản phẩm cần cập nhật: ")
    
    index, product = find_product(product_id)
    if index is None:
        print("❌ Không tìm thấy mã sản phẩm cần cập nhật!")
        return
    
    print(f"Đang cập nhật sản phẩm: {product['product_name']} ({product['product_id']})")
    
    # Cập nhật từng trường
    new_name = input("Nhập tên sản phẩm mới (Enter để giữ nguyên): ").strip()
    if new_name:
        product["product_name"] = new_name
    
    try:
        new_price = input("Nhập giá mới (Enter để giữ nguyên): ").strip()
        if new_price:
            price = int(new_price)
            if price <= 0:
                print("❌ Giá phải lớn hơn 0!")
            else:
                product["price"] = price
                
        new_qty = input("Nhập số lượng mới (Enter để giữ nguyên): ").strip()
        if new_qty:
            qty = int(new_qty)
            if qty < 0:
                print("❌ Số lượng không được âm!")
            else:
                product["quantity"] = qty
    except ValueError:
        print("❌ Dữ liệu nhập vào không hợp lệ!")
        return
    
    print("✅ Cập nhật thông tin sản phẩm thành công!")


def delete_product():
    """Chức năng 4: Xóa sản phẩm"""
    print("\n--- Xóa sản phẩm ---")
    product_id = input("Nhập mã sản phẩm cần xóa: ")
    
    index, product = find_product(product_id)
    if index is None:
        print("❌ Không tìm thấy mã sản phẩm cần xoá!")
        return
    
    confirm = input(f"Bạn có chắc muốn xóa {product['product_name']} (Y/N)? ").strip().upper()
    if confirm == "Y":
        del product_list[index]
        print("✅ Xóa sản phẩm thành công!")
    else:
        print("Đã hủy thao tác xóa.")


def main():
    """Chương trình chính"""
    while True:
        print("\n" + "="*50)
        print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm mới")
        print("3. Cập nhật thông tin sản phẩm")
        print("4. Xóa sản phẩm theo mã")
        print("5. Thoát chương trình")
        print("="*50)
        
        choice = input("Nhập lựa chọn (1-5): ").strip()
        
        if choice == "1":
            display_products()
        elif choice == "2":
            add_product()
        elif choice == "3":
            update_product()
        elif choice == "4":
            delete_product()
        elif choice == "5":
            print("\nThoát chương trình. Tạm biệt!")
            break
        else:
            print("❌ Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")


# Chạy chương trình
if __name__ == "__main__":
    main()