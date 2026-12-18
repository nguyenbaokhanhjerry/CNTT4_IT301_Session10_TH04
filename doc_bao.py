"""Nghiệp vụ nút Quay lại, Tiến tới trên ứng dụng đọc báo VnExpress.

current là bài đang đọc. back giữ các bài có thể quay lại (bài gần nhất ở cuối).
forward là list dùng như ngăn xếp, phần tử cuối là bài sẽ tiến tới trước.
"""
from collections import deque

MAX_BACK = 5


class Reader:
    """Trạng thái người đọc, bắt đầu ở trang chủ A100."""

    def __init__(self):
        self.current = "A100"
        self.back = deque(maxlen=MAX_BACK)
        self.forward = []


def check_code(text):
    """Kiểm tra và chuẩn hóa mã bài viết."""
    code = text.strip().upper()
    if len(code) != 4 or code[0] != "A" or not code[1:].isdigit():
        raise ValueError("Mã bài phải có dạng A và 3 chữ số")
    return code


def visit(reader, text):
    """Mở bài mới, lưu bài hiện tại để có thể quay lại."""
    code = check_code(text)

    if code == reader.current:
        raise ValueError(f"Bạn đang đọc bài {reader.current}")

    reader.back.append(reader.current)
    reader.current = code
    reader.forward.clear()
    return reader.current


def go_back(reader):
    """Quay lại bài gần nhất; bài vừa rời đi được đưa vào forward."""
    if not reader.back:
        raise ValueError("Không có bài để quay lại")

    reader.forward.append(reader.current)
    reader.current = reader.back.pop()
    return reader.current


def go_forward(reader):
    """Tiến tới bài vừa rời đi bằng thao tác Quay lại."""
    if not reader.forward:
        raise ValueError("Không có bài để tiến tới")

    reader.back.append(reader.current)
    reader.current = reader.forward.pop()
    return reader.current


def history(reader, which):
    """Trả về lịch sử theo thứ tự sẽ được mở; không thay đổi dữ liệu gốc."""
    if which == "back":
        return list(reversed(reader.back))
    if which == "forward":
        return list(reversed(reader.forward))
    raise ValueError("Loại lịch sử không hợp lệ")
