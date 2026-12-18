"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def show_history(reader):
    """Menu phụ để xem danh sách có thể quay lại hoặc tiến tới."""
    while True:
        print()
        print("===== XEM LỊCH SỬ =====")
        print("1. Danh sách quay lại")
        print("2. Danh sách tiến tới")
        print("3. Quay lại menu chính")
        choice = input("Chọn chức năng (1-3): ").strip()

        match choice:
            case "1":
                articles = history(reader, "back")
                print("Lịch sử quay lại:")
                if articles:
                    for code in articles:
                        print(code)
                else:
                    print("(trống)")
            case "2":
                articles = history(reader, "forward")
                print("Lịch sử tiến tới:")
                if articles:
                    for code in articles:
                        print(code)
                else:
                    print("(trống)")
            case "3":
                return
            case _:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 3")


def main():
    """Vòng lặp menu chính; lỗi thao tác chỉ in thông báo và tiếp tục."""
    reader = Reader()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print(f"Đang đọc: {reader.current}")
            case "2":
                text = input("Mã bài: ")
                try:
                    print(f"Đang đọc: {visit(reader, text)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                try:
                    print(f"Đang đọc: {go_back(reader)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                try:
                    print(f"Đang đọc: {go_forward(reader)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "5":
                show_history(reader)
            case "6":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")


if __name__ == "__main__":
    main()
