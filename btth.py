raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    choice = int( input("""===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
Nhập lựa chọn của bạn (1-4): """))
    match choice:
        case 4:
            break
        case 1:
            print(f"Dữ liệu gốc: '{raw_input}'")
        case 2:
            name = raw_input.split()
            fullname = " ".join(name[:-1])
            print(f"Tên sau khi chuẩn hóa: '{fullname.title()}'")
            birth_year = int(raw_input.split()[-1])  # Giả định năm sinh là từ cuối cùng
            age = 2026 - birth_year
            print(f"Tuổi: {age}")
        case 3:
            fullname,year = raw_input.strip().split(";")
            fullname = fullname.strip()
            year = year.strip()
            parts = fullname.split()
            email = f"{parts[0][0].lower()}{parts[-1].lower()}@example.com"
            id_code = f"{parts[0][0].upper()}{parts[-1][0].upper()}{year[3:]}"
            print(f"Email: {email}")
            print(f"Mã ID: {id_code}")