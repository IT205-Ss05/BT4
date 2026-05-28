print(" ============== ĐÁNH Giá SĨ số lớp học ===============")
branch_quantity = int(input("Nhập số lượng chi nhánh : "))
class_in_branch = 2
for branch in range(1,branch_quantity + 1):
    print(f"Chi nhánh {branch} :\n")
    for class_in in range(1,class_in_branch +1):
        student = int(input(f"Nhập số học viên đi học của lớp {class_in} : "))
        while student < 0:
            print("so hoc vien khong hop le, vui long nhap lai \n")
            student = int(input(f"Nhập số học viên đi học của lớp {class_in} : "))
            
        if(student == 0):
            print("Lớp vằng toàn bộ. Bỏ qua kiểm tra trạng thái !")
        elif(student < 20):
            print(f"Chi nhánh {branch}, lớp {class_in} : cần được nhắc nhở theo thời gian !")
        else:
            print(f"Chi nhánh {branch}, lớp {class_in} : lớp học ổn định !")
        
        
    