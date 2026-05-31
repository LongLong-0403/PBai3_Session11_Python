'''
(1) Phân tích và thiết kế giải pháp
1. Phân tích Input / Output
Input:
Người dùng nhập:
- Menu lựa chọn → int
- Mã sản phẩm → string
- Tên sản phẩm → string
- Giá sản phẩm → int
- Số lượng sản phẩm → int
Output:
- Hiển thị danh sách sản phẩm
- Thông báo thêm / cập nhật / xóa thành công
- Báo lỗi khi dữ liệu không hợp lệ
2. Giải pháp
- Dùng list để lưu danh sách sản phẩm
- Mỗi sản phẩm là 1 dictionary:
{
    "product_id": "",
    "product_name": "",
    "price": 0,
    "quantity": 0
}
- Dùng strip() để xóa khoảng trắng
- Dùng upper() chuẩn hóa mã sản phẩm
- Dùng vòng lặp kiểm tra trùng mã
- Dùng try except kiểm tra dữ liệu số
- Dùng while True tạo menu
3. Pseudocode
Khởi tạo products
WHILE True
 In menu
 Nhập lựa chọn
    Nếu 1:
     hiển thị danh sách
    Nếu 2:
     nhập dữ liệu
        chuẩn hóa mã
        kiểm tra trùng
        kiểm tra giá và số lượng
        thêm sản phẩm
    Nếu 3:
        nhập mã
        tìm sản phẩm
        cập nhật dữ liệu
    Nếu 4:
        nhập mã
        tìm sản phẩm
        xóa sản phẩm
    Nếu 5:
        thoát
    Ngược lại:
        báo lỗi

'''
products = [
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
    print("5. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        if len(products) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")

            for i in range(len(products)):

                print(
                    f"{i+1}. Mã SP: {products[i]['product_id']} | "
                    f"Tên: {products[i]['product_name']} | "
                    f"Giá: {products[i]['price']} | "
                    f"Số lượng: {products[i]['quantity']}"
                )
    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        duplicate = False
        for item in products:
            if item["product_id"] == product_id:
                duplicate = True
                break
        if duplicate:
            print("Mã sản phẩm bị trùng")
            continue
        product_name = input("Nhập tên sản phẩm: ")
        try:
            price = int(input("Nhập giá sản phẩm: "))
            quantity = int(input("Nhập số lượng sản phẩm: "))
            if price <= 0 or quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue
        except ValueError:
            print("Giá/Số lượng không hợp lệ")
            continue
        products.append(
            {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }
        )
        print("Thêm sản phẩm thành công")
    elif choice == 3:
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for item in products:

            if item["product_id"] == product_id:

                found = True

                item["product_name"] = input(
                    "Nhập tên mới: "
                )
                try:

                    new_price = int(
                        input("Nhập giá mới: ")
                    )

                    new_quantity = int(
                        input("Nhập số lượng mới: ")
                    )

                    if new_price <= 0 or new_quantity <= 0:

                        print("Giá/Số lượng không hợp lệ")
                        break
                    item["price"] = new_price
                    item["quantity"] = new_quantity
                    print("Cập nhật thành công")
                except ValueError:
                    print("Giá/Số lượng không hợp lệ")
                break
        if found == False:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
    elif choice == 4:
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()
        found = False
        for item in products:
            if item["product_id"] == product_id:
                products.remove(item)
                found = True
                print("Xóa sản phẩm thành công")
                break
        if found == False:
            print("Không tìm thấy mã sản phẩm cần xoá!")
    elif choice == 5:
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")