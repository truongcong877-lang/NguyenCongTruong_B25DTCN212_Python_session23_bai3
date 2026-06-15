from core.logistics import display_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_eta
from utils.file_helper import initialize_log_directory

def main():
    flights = [
        {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
        {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
    ]

    while True:
        choice = input('''===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====
1. Hiển thị lịch trình và Thống kê hậu cần
2. Tiếp nhận chuyến bay mới
3. Tính thời gian hạ cánh dự kiến (ETA)
4. Khởi tạo thư mục lưu trữ log hệ thống
5. Thoát chương trình
==================================================
Nhập lựa chọn của bạn: ''')

        match choice:
            case '1':
                display_logistics(flights)
            case '2':
                add_new_flight(flights)
            case '3':
                calculate_eta(flights)
            case '4':
                initialize_log_directory()
            case '5':
                print("\nCảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("[LỖI] Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")

if __name__ == "__main__":
    main()