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

    try:
        main_choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if main_choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    elif main_choice == 2:

        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            try:
                sub_choice = int(input("Nhập lựa chọn: "))
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                continue

            if sub_choice == 1:
                order_code = input(
                    "Nhập mã đơn hàng: "
                ).strip().upper()

                status = input(
                    "Nhập trạng thái: "
                ).strip().upper()

                new_order = f"{order_code} - {status}"

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            elif sub_choice == 2:
                try:
                    position = int(
                        input("Nhập vị trí cần sửa: ")
                    )
                except ValueError:
                    print("Vị trí không hợp lệ!")
                    continue

                index = position - 1

                if 0 <= index < len(order_list):
                    order_code = input(
                        "Nhập mã đơn hàng mới: "
                    ).strip().upper()

                    status = input(
                        "Nhập trạng thái mới: "
                    ).strip().upper()

                    order_list[index] = (
                        f"{order_code} - {status}"
                    )

                    print("Cập nhật đơn hàng thành công!")
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            elif sub_choice == 3:
                try:
                    position = int(
                        input("Nhập vị trí cần xóa: ")
                    )
                except ValueError:
                    print("Vị trí không hợp lệ!")
                    continue

                index = position - 1

                if 0 <= index < len(order_list):
                    removed_order = order_list.pop(index)

                    print("Đã xóa đơn hàng:")
                    print(removed_order)
                else:
                    print("Không tồn tại đơn hàng ở vị trí này!")

            elif sub_choice == 4:
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    elif main_choice == 3:

        pending_count = 0
        delivering_count = 0
        completed_count = 0
        cancelled_count = 0

        for order in order_list:
            parts = order.split(" - ")

            if len(parts) == 2:
                status = parts[1]

                if status == "PENDING":
                    pending_count += 1

                elif status == "DELIVERING":
                    delivering_count += 1

                elif status == "COMPLETED":
                    completed_count += 1

                elif status == "CANCELLED":
                    cancelled_count += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print(f"PENDING: {pending_count}")
        print(f"DELIVERING: {delivering_count}")
        print(f"COMPLETED: {completed_count}")
        print(f"CANCELLED: {cancelled_count}")
        print(f"Tổng số đơn hàng: {len(order_list)}")

    elif main_choice == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")