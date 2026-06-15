from datetime import datetime, timedelta

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id_search = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    target_flight = None
    for flight in flights:
        if flight["flight_id"].upper() == flight_id_search:
            target_flight = flight
            break
            
    if not target_flight:
        print(f"[LỖI] Không tìm thấy chuyến bay có mã {flight_id_search}!")
        return

    try:
        depart_time = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")

        eta_time = depart_time + timedelta(minutes=target_flight["duration_min"])
        
        eta_str = eta_time.strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"-> Chuyến bay {target_flight['flight_id']} cất cánh lúc: {target_flight['depart_time']}")
        print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_str}")
        
    except ValueError:
        print("[LỖI] Dữ liệu thời gian của chuyến bay này trong hệ thống bị sai định dạng!")