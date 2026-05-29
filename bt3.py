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
    print("\n========== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY ==========")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    match choice:

        case "1":

            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")

            else:
                print("\nDanh sách sản phẩm hiện tại:")

                for i, v in enumerate(product_list, start=1):
                    print(
                        f"{i}. Mã SP: {v['product_id']} | "
                        f"Tên: {v['product_name']} | "
                        f"Giá: {v['price']} | "
                        f"Số lượng: {v['quantity']}"
                    )

        case "2":

            tim_thay = False

            msp = input("Nhập mã sản phẩm: ")
            ma_san_pham = msp.strip().upper()

            for san_pham in product_list:

                if san_pham["product_id"] == ma_san_pham:
                    tim_thay = True
                    print("Mã sản phẩm bị trùng")
                    break

            if not tim_thay:

                ten_sp = input("Nhập tên sản phẩm: ")

                gia = input("Nhập giá sản phẩm: ")
                so_luong = input("Nhập số lượng sản phẩm: ")

                if not gia.isdigit() or not so_luong.isdigit():
                    print("Giá/Số lượng không hợp lệ")
                    continue

                gia = int(gia)
                so_luong = int(so_luong)

                if gia <= 0 or so_luong <= 0:
                    print("Giá/Số lượng không hợp lệ")
                    continue

                new_product = {
                    "product_id": ma_san_pham,
                    "product_name": ten_sp,
                    "price": gia,
                    "quantity": so_luong
                }

                product_list.append(new_product)

                print("Thêm sản phẩm thành công")

        case "3":

            msp = input("Nhập mã sản phẩm cần cập nhật: ")
            ma_san_pham = msp.strip().upper()

            tim_thay = False

            for san_pham in product_list:

                if san_pham["product_id"] == ma_san_pham:

                    tim_thay = True

                    ten_moi = input("Nhập tên sản phẩm mới: ")

                    gia_moi = input("Nhập giá mới: ")
                    so_luong_moi = input("Nhập số lượng mới: ")

                    if not gia_moi.isdigit() or not so_luong_moi.isdigit():
                        print("Giá/Số lượng không hợp lệ")
                        break

                    gia_moi = int(gia_moi)
                    so_luong_moi = int(so_luong_moi)

                    if gia_moi <= 0 or so_luong_moi <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                    san_pham["product_name"] = ten_moi
                    san_pham["price"] = gia_moi
                    san_pham["quantity"] = so_luong_moi

                    print("Cập nhật sản phẩm thành công")

                    break

            if not tim_thay:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

        case "4":

            msp = input("Nhập mã sản phẩm cần xóa: ")
            ma_san_pham = msp.strip().upper()

            tim_thay = False

            for san_pham in product_list:

                if san_pham["product_id"] == ma_san_pham:

                    product_list.remove(san_pham)

                    tim_thay = True

                    print("Xóa sản phẩm thành công")

                    break

            if not tim_thay:
                print("Không tìm thấy mã sản phẩm cần xoá!")

        case "5":

            print("Thoát chương trình")

            break

        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")