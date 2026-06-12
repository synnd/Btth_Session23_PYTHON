def find_employee(attendance_book, emp_id):
    for employee in attendance_book:
        if employee["id"] == emp_id:
            return employee

    return None


def clock_in(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    if find_employee(attendance_book, emp_id):
        print("Lỗi: Mã nhân viên đã tồn tại!")
        return

    name = input("Nhập tên nhân viên: ")

    clock_in_time = input("Nhập giờ vào (HH:MM): ")

    new_employee = {
        "id": emp_id,
        "name": name,
        "times": (clock_in_time,None)
    }
    attendance_book.append(new_employee)
    print(
        f"Thành công: Đã ghi nhận {emp_id} "
        f"chấm công vào lúc {clock_in_time}!")



def clock_out(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    employee = find_employee(attendance_book,emp_id)
    if employee is None:
        print("Không tìm thấy nhân viên!")
        return

    clock_out_time = input("Nhập giờ ra (HH:MM): ")
    old_clock_in = employee["times"][0]
    new_times = (
        old_clock_in,
        clock_out_time
    )
    employee["times"] = new_times
    print(
        f"Thành công: {emp_id} "
        f"đã chấm công ra lúc {clock_out_time}"
    )