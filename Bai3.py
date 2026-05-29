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

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, 1):
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Số lượng: {prod['quantity']}")
                
    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        
        is_duplicate = False
        for prod in product_list:
            if prod["product_id"] == product_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("Mã sản phẩm này đã tồn tại trong hệ thống!")
        else:
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = int(input("Nhập giá sản phẩm: "))
            quantity = int(input("Nhập số lượng sản phẩm: "))
            
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công!")

    elif choice == "3":
        search_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                found_product = prod
                break
        
        if found_product:
            found_product["product_name"] = input("Nhập tên sản phẩm mới: ").strip()
            found_product["price"] = int(input("Nhập giá sản phẩm mới: "))
            found_product["quantity"] = int(input("Nhập số lượng tồn kho mới: "))
            print("Cập nhật thông tin sản phẩm thành công!")
        else:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == "4":
        delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        found_index = -1
        for index, prod in enumerate(product_list):
            if prod["product_id"] == delete_id:
                found_index = index
                break
        
        if found_index != -1:
            removed_product = product_list.pop(found_index)
            print(f"Đã xóa thành công sản phẩm: {removed_product['product_name']} ({delete_id})")
        else:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == "5":
        print("Thoát chương trình!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")
