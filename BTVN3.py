raw_data = "  eMP-001; nguyen van a ;0987654321;sale | " \
" Emp-002; Tran Thi B; 0912-345-678 ; mkt |" \
" EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("Hệ Thống Quản Lý Nhân Sự")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = int(input("Chọn chức năng: "))
    match(choice):
        case 1:
            print(raw_data)
        case 2:          
            data = raw_data.strip().split("|")
            for i in data:
                parts = i.strip().split(";")

                id = parts[0].upper().strip()
                full_name = parts[1].title()
                departments = parts[3].upper()
                number = parts[2].strip().replace("-", "")

                if number.isdigit():
                    number = "******" + number[-4:]
                else:
                    number = "Invalid Format"
                print(f"{id:<10}{full_name:<25}{departments:<15}{number}")
        case 3:
            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
            data = raw_data.strip().split("|")
            found = False
            for i in data:
                parts = i.strip().split(";")

                id = parts[0].upper().strip()
                full_name = parts[1].strip().title()
                departments = parts[3].strip().upper()
                number = parts[2].strip().replace("-", "")

                if number.isdigit():
                    number = "******" + number[-4:]
                else:
                    number = "Invalid Format"

                if id == search_id:
                    print(f"{id:<10}{full_name:<25}{departments:<15}{number}")
                    found = True
                    break

            if not found:
                print("không tìm thấy nhân viên")
        case 4:
            print("Đang thoát")
            break
        case _:
            print("Lựa chọn không hợp lệ")

# Input: raw_data (str), choice (int), search_id (str).
# Output: chuỗi gốc, bảng nhân viên đã chuẩn hóa, hoặc kết quả tìm kiếm.
# Giải pháp: tách | để lấy nhân viên, tách ; để lấy trường.
# Dùng strip(), upper(), title(), replace(), isdigit() để chuẩn hóa và kiểm tra dữ liệu.
# In kết quả bằng f-string để căn lề và hiển thị bảng.