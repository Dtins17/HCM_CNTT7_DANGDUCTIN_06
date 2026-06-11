def menu():
    print("="*50)
    print(" Quản Lí Đặt Phòng ".center(50))
    print("="*50)
    print("1.Hiển thị danh lịch đặt")
    print("2. Đăng ký lịch đặt phòng mới")
    print("3. Cập nhật thông tin lịch hẹn")
    print("4. Hủy/Xóa lịch đặt phòng")
    print("5. Tìm kiếm lịch đặt phòng")
    print("6. Thống kê mật độ sử dụng")
    print("7. Phân loại khung giờ tự động")
    print("8. Thoát chương trình")
    print("="*50)
def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống, Nhập lại!")
            continue
        
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, Nhập lại!")
                continue

        if input_type == "match":
            try:
                value = int(user_input)
                if value < 0 or value > 50:
                    print("Dữ liệu phải nằm trong khoảng từ 0 đến 50")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, Nhập lại!")
                continue
        return user_input

def classify_time(time):
    if time < 2:
        return "Ngắn"
    elif time >= 2 and time < 4:
        return "Tiêu chuẩn"
    elif time >= 4 and time < 6:
        return "Dài"
    else:
        return "Quá tải (cần xem xét lại)"
        
def display_list(list_rooms: list[dict]):
    if not list_rooms:
        print("Danh sách phòng đang trống")
        return
    print("="*100)
    print(" Danh Sách Lịch Đặt ".center(100))
    print(f"{"Mã định danh":<8}| {"Tên phòng":<10}| {"Tên người/Phòng ban đặt":<10}| {"Giờ bắt đầu sử dụng":<10}| {"Giờ kết thúc sử dụng":<10}| {"Tổng thời lượng":<10}| {"Phân loại khung thời gian":<10}")
    for list_dict in list_rooms:
        print(f"{list_dict.get('booking_id').upper():<8}| {list_dict.get('name_rooms'):<10}| {list_dict.get('name'):<10}| {list_dict.get('time_start'):<10}| {list_dict.get('time_end'):<10}| {list_dict.get('total_time'):<10}| {list_dict.get('classify_time'):<10}")
        
def add_room(list_rooms):
    while True:
        booking_id = validate_input("Nhập vào Booking ID: ")
        for list in list_rooms:
            if (booking_id.lower() == list.get("id").lower()):
                print("Mã Booking ID trùng, Nhập lại!")
                break
        else:
            name_rooms = validate_input("Nhập vào tên phòng họp đăng ký: ")
            name = validate_input("Nhập vào tên người/Phòng ban đặt: ")
            time_start = validate_input("Nhập vào giờ bắt đầu: ", "int")
            time_end = validate_input("Nhập vào giờ kết thúc: ", "int")
            total_time = time_end - time_start
            
            new_room = { 
                "booking_id": booking_id, 
                "name_rooms": name_rooms, 
                "name": name, 
                "time_start": time_start, 
                "time_end": time_end,
                "total_time": total_time,
                
            }
            list_rooms.append(new_room)
            print("Đăng ký thành công!")
            break
        
def remove_room(list_rooms):
    if not list_rooms:
        print("Danh sách phòng trống!")
        return
    id_delete = validate_input("Nhập vào mã  phòng cần hủy: ")
    for room in list_rooms:
        if (id_delete.lower() == room.get("booking_id").lower()):
            ip = input("Bạn có chắc muốn hủy lịch đặt phòng này không?(Y/N)")
            if ip == "Y":
                list_rooms.remove(room)
            print("Đã hủy lịch!")
            break
    else:
        print("Không tìm thấy phòng cần hủy!")
        
def main():
    list_rooms = []
    while True:
        menu()
        choice = input("Nhập lựa chọn: ")
        match (choice):
            case "1":
                display_list(list_rooms)
            case "2":
                add_room(list_rooms)
            case "3":
                pass
            case "4":
                remove_room(list_rooms)
            case "5":
                pass
            case "6":
                pass
            case "7":
                pass
            case "8":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ! ")

main()
