import math

def display_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flights:
        print("Hiện tại chưa có chuyến bay nào trong hệ thống.")
        return
        
    for index, flight in enumerate(flights, start=1):
        water_boxes = math.ceil(flight["passengers"] / 10)
        
        print(f"{index}. Mã: {flight['flight_id']} | Khởi hành: {flight['depart_time']} | Số khách: {flight['passengers']:<3} | Dự phòng: {water_boxes} thùng nước.")