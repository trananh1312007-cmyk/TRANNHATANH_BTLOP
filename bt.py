staffs = []
next_id = 101

while True:
    print("\n===== QUẢN LÝ NHÂN SỰ =====")
    print("1. Thêm nhân viên mới")
    print("2. danh sách nhân viên")
    print("3. tìm kiếm nhân viên theo mã ")
    print("4. xóa nhân viên khỏi hệ thống ")
    print("5. thoát chương trình")
    
    choice = input(" Chọn chức năng (1-5): ")
    
    match choice:
        case "1":
            name = input ("Nhập tên nhân viên: ")
            salary = float(input("Nhập lương: "))
            staff = {
                "id": next_id,
                "name": name,
                "salary": salary
            }
            staffs.append(staff)
            print(f"Thêm nhân viên thành công! ID: {next_id}")
            next_id += 1
        case "2":
            if len(staffs) == 0:
                print("chưa có dữ liệu nhân sự !")
            else:
                print("\nID\tTên\t\tLương")
                for staff in staffs:
                    print(f"{staff['id']}\t{staff['name']}\t\t{staff['salary']}")
                    
        case "5":
            print("Thoát chương trình!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")