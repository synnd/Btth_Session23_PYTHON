from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("\n--- ĐÁNH GIÁ VI PHẠM ---")

    for employee in attendance_book:
        clock_in = employee["times"][0]
        clock_out = employee["times"][1]

        if clock_out is None:
            print(f"{employee['id']} - ""Chưa hoàn thành ca làm việc")
            continue

        start = datetime.strptime(clock_in,"%H:%M")
        end = datetime.strptime(clock_out,"%H:%M")

        limit_time = datetime.strptime( "10:00", "%H:%M")

        if start > limit_time:
            print(f"{employee['id']} - ""Vi phạm: Đến muộn quá 90 phút.")
            
        else:
            working_time = end - start
            hours = working_time.total_seconds() / 3600
            if hours < 9:
                print(
                    f"{employee['id']} - "
                    "Vi phạm: Về sớm, "
                    "chưa hoàn thành đủ 9 tiếng."
                )
            else:
                print(
                    f"{employee['id']} - "
                    "Hợp lệ: Hoàn thành ca làm việc."
                )