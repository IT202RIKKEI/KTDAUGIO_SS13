# menu

next_id = 101


list_employee = []

while True:
    
    try:
        print("=" * 30)
        print("QUẢN LÝ NHÂN SỤ - STAFF MANAGER")
        print("=" * 30)
        print("""1. Thêm nhân viên mới
2. Danh sách nhân viên
3. Xóa nhân viên ra khỏi hệ thống
4. Thoát chương trình""")
        print("=" * 30)
        
        user_choice = int(input("Mời bạn nhập vào lựa chọn: "))
        
        match user_choice:
            case 1:
                # Thêm nhân viên mới
                while True:
                    new_employee_name = input("Mời bạn nhập vào tên nhân viên mới: ").strip()
                    
                    # validate tên    
                    if not new_employee_name:
                        print("Tên không được để trống")
                        continue
                    break
                    # validate lương
                while True:
                    try:
                        new_employee_salary = float(input("Mời bạn nhập vào mức lương nhân viên: "))
                        
                        if new_employee_salary <= 0 or not new_employee_salary:
                            print("Không được để trống hoặc nhập số âm")
                            continue
                        break
                    except ValueError:
                        print("Không được để trống hoặc nhập sai kiểu ")
                        continue
                
                #nếu k có lỗi gì thì thêm
                new_employee = {
                    "id": next_id,
                    "employee_name": new_employee_name,
                    "employee_salary": new_employee_salary
                }
                
                list_employee.append(new_employee)
                print(f"Thêm nhân viên thành công! ID: {next_id}")
                next_id += 1
                 
                
                    
            case 2:
                # nếu rỗng thì in rỗng
                if len(list_employee) == 0:
                    print("Chưa có dữ liệu nhân sự!")
                    continue
                # có r thì in
                # header
                print(f"{'ID':<6} | {'TÊN NHÂN VIÊN':<20} | {'MỨC LƯƠNG':<12}")
                print("-" * 40)
                
                for employee in list_employee:
                    print(f"{employee['id']:<6} | {employee['employee_name']:<20} | {employee['employee_salary']:<12}")
                
            case 3:
                
                delete_employee_id = int(input("Mời bạn nhập vào id cần xóa: "))
                is_found = False
                
                # nếu tìm thấy
                for index , employee in enumerate(list_employee):
                    if employee['id'] == delete_employee_id:
                        del list_employee[index]
                        is_found = True
                        print(f"Đã xóa thành công id: {delete_employee_id}")
                        
                if not is_found:
                    print(f"Không tìm thấy: {delete_employee_id}")
                
            case 4:
                print("Đã thoát chương trình thành công!")
                break
            case _:
                print("Không có lựa chọn bạn nhập vào")

    except ValueError:
        print("Không được nhập khác 1-5")
        