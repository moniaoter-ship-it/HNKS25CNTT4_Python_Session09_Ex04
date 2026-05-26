order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    # Hiển thị danh sách
    if choice == "1":
        for i in range(len(order_list)):
            print(i + 1, ".", order_list[i])

    # Cập nhật
    elif choice == "2":
        print("\n1.Thêm")
        print("2.Sửa")
        print("3.Xóa")
        print("4.Quay lại")

        update = input("Chọn: ")

        if update == "1":
            code = input("Mã đơn: ").strip().upper()
            status = input("Trạng thái: ").strip().upper()

            order_list.append(code + " - " + status)

        elif update == "2":
            pos = int(input("Vị trí: "))
            code = input("Mã mới: ").strip().upper()
            status = input("Trạng thái: ").strip().upper()

            order_list[pos-1] = code + " - " + status

        elif update == "3":
            pos = int(input("Vị trí xóa: "))
            print("Đã xóa:", order_list.pop(pos-1))

    # Thống kê
    elif choice == "3":
        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:
            status = order.split(" - ")[1]

            if status == "PENDING":
                pending += 1
            elif status == "DELIVERING":
                delivering += 1
            elif status == "COMPLETED":
                completed += 1
            elif status == "CANCELLED":
                cancelled += 1

        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)

    elif choice == "4":
        print("Thoát chương trình")
        break