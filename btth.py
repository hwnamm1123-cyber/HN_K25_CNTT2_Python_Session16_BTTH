# String dùng để chuẩn hóa, tách và ghép dữ liệu bằng
# strip(), upper(), title(), split(), join()
# List dùng để lưu kho máu dưới dạng List of Strings
# find_blood_index() trả về index hoặc -1
# Các hàm còn lại xử lý nghiệp vụ và không trả về giá trị
# String là immutable nên khi sửa phải split -> cập nhật -> join

blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_index(inventory, blood_id):
    blood_id = blood_id.strip().upper()
    for i in range(len(inventory)):
        if inventory[i].startswith(blood_id + "-"):
            return i
    return -1


def display_inventory(inventory):
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")

    for blood in inventory:
        data = blood.split("-")

        blood_id = data[0]
        donor = data[1]

        if data[3] == "":
            blood_group = data[2] + "-"
            volume = data[4]
            expiry = data[5]
        else:
            blood_group = data[2]
            volume = data[3]
            expiry = data[4]

        total_volume += int(volume)

        print(f"{blood_id} | {donor} | {blood_group} | {volume} ml | {expiry}")

    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if len(blood_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_index(inventory, blood_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor = input("Nhập tên người hiến: ").strip().title()

    if len(donor) == 0:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    record = "-".join([
        blood_id,
        donor,
        blood_group,
        volume,
        expiry
    ])

    inventory.append(record)

    print(f"Thành công: Đã nhập túi máu {blood_id} vào kho!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(record)


def update_expiry(inventory):
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if len(blood_id) == 0:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    index = find_blood_index(inventory, blood_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return
    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    data = inventory[index].split("-")

    if data[3] == "":
        data[5] = new_expiry
    else:
        data[4] = new_expiry

    inventory[index] = "-".join(data)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")


def remove_blood_bag(inventory):
    print("--- XUẤT / HỦY TÚI MÁU ---")
    blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if len(blood_id) == 0:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
    index = find_blood_index(inventory, blood_id)
    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return
    inventory.pop(index)
    print(f"Thành công: Đã xuất túi máu {blood_id} khỏi kho!")


def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                display_inventory(blood_inventory)
            case "2":
                add_blood_bag(blood_inventory)
            case "3":
                update_expiry(blood_inventory)
            case "4":
                remove_blood_bag(blood_inventory)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()