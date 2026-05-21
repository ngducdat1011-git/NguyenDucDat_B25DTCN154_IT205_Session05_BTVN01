for branch in range(1, 4):

    total_students = 0

    print(f"Nhập dữ liệu cho Chi nhánh {branch}")

    for classroom in range(1, 4):
        students = int(input(f"Lớp {classroom}: "))
        total_students += students

    print(f"Chi nhánh {branch}: {total_students} học viên")
    
""" 
1. Phân tích lỗi: 
- do chương trình hiện tại duyệt theo tháng trước, rồi mới đến chi nhánh, nên dữ liệu được nhóm theo tháng thay vì theo từng chi nhánh
- Vòng lặp ngoài phải duyệt theo chi nhánh
- Vòng lặp trong phải duyệt theo tháng

"""