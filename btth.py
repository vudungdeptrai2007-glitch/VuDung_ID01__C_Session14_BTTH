
grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<10} | {'Tên Học Sinh':<20} | {'Điểm Toán':<10} | {'Điểm Anh':<10} | ĐTB")
    print("-" * 75)
    for student in book:

        maths = student["info"][0]
        english = student["info"][1]
        dtb = (maths + english) / 2
        print(f"{student['id']:<10} | {student['name']:<20} | {maths:<10} | {english:<10} | {dtb:<10.2f}")
    print("-" * 75)


def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").upper()
        is_exist = False
        for student in book:
            if student["id"] == student_id:
                is_exist = True
                break
            
        if is_exist:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại!")
        else:
            break

    student_name = input("Nhập tên học sinh: ")
    maths = float(input("Nhập điểm Toán: "))
    english = float(input("Nhập điểm Anh: "))
    info = (maths, english)

    new_student = {
        "id": student_id,
        "name": student_name,
        "info": info
    }
    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!")



def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").upper()
    for student in book:
        if student["id"] == student_id:
            maths = float(input("Nhập điểm Toán mới: "))
            english = float(input("Nhập điểm Anh mới: "))
            student["info"] = (maths, english)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!")
            return

    print("Không tìm thấy học sinh!")


def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").upper()

    for student in book:
        if student["id"] == student_id:
            book.remove(student)
            print(f"Thành công: Đã xóa hồ sơ học sinh {student_id}!")
            return

    print("Không tìm thấy học sinh!")

def main():

    while True:

        print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
""")
        choice = input("Chọn chức năng (1-5): ")

        match choice:

            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)
            case "3":
                update_scores(grade_book)
            case "4":
                delete_student(grade_book)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()
