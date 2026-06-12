from tabulate import tabulate


def display_records(attendance_book):
    if not attendance_book:
        print("Danh sách chấm công trống!")
        return

    table = []
    for employee in attendance_book:
        clock_in = employee["times"][0]
        clock_out = employee["times"][1]

        if clock_out is None:
            clock_out = "[Đang làm việc]"

        table.append([
            employee["id"],
            employee["name"],
            clock_in,
            clock_out
        ])

    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(
        table,
        headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"],
        tablefmt="simple"
    ))
