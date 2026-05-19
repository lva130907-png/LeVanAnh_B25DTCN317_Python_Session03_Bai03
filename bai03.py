fag = 1
while fag <= 3:
    code = input("Mã nhân viên ( ví dụ NV001 ): ")
    full_name = input("Họ và tên nhân viên: ")
    department = input("Phòng ban không tác ( ví dụ: IT, Marketing): ")

    if code == "" or code == " " or full_name == "" or full_name == " ":
        print("CẢNH BÁO, DỮ LIỆU tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này!")
    else: 
        print("--- PHIẾU HÒ SƠ ĐIỆN TỬ ---")
        print("Mã nhân viên: ",code)
        print("Tên nhân viên: ",full_name)
        print("Phòng ban nhân viên: ",department)

    fag += 1