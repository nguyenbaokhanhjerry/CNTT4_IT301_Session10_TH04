# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng             | Dữ liệu nhập (kiểu)                                  | Kết quả khi hợp lệ                                                                                                 | Trường hợp lỗi / bẫy                                                                                                                                              |
| ----------------------- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem bài đang đọc | Không có                                               | In Đang đọc: <current></current>                                                                                    | Không làm thay đổi current, back, forward                                                                                                                          |
| 2. Mở bài             | Mã bài (chuỗi)                                        | Chuẩn hóa mã thành chữ hoa, lưu bài hiện tại vào back, mở bài mới và xóa forward; in Đang đọc: <mã> | Mã sai: Lỗi: Mã bài phải có dạng A và 3 chữ số. Mở lại bài hiện tại: Lỗi: Bạn đang đọc bài <mã>. Mã nhập chữ thường như a201 vẫn hợp lệ |
| 3. Quay lại            | Không có                                               | Lấy bài cuối của back làm current, đưa bài vừa rời đi vào forward; in bài mới                            | Khi back rỗng: Lỗi: Không có bài để quay lại                                                                                                                   |
| 4. Tiến tới           | Không có                                               | Lấy phần tử cuối forward làm current, đưa bài vừa rời đi vào back; in bài mới                            | Khi forward rỗng: Lỗi: Không có bài để tiến tới                                                                                                               |
| 5. Xem lịch sử        | Chọn 1 (quay lại), 2 (tiến tới), 3 (về menu chính) | In danh sách theo thứ tự bài sẽ được mở trước. Nếu không có bài thì in (trống).                       | Lựa chọn menu phụ khác 1-3: in Lỗi: Vui lòng chọn chức năng từ 1 đến 3. Chỉ xem, không thay đổi hai danh sách                                         |
| 6. Thoát               | Không có                                               | In Đã thoát chương trình và kết thúc vòng lặp                                                               | —                                                                                                                                                                     |
| Menu chính             | Chọn chuỗi 1-6                                         | Thực hiện chức năng tương ứng                                                                                   | Lựa chọn khác 1-6: in Lỗi: Vui lòng chọn chức năng từ 1 đến 6, sau đó hiện lại menu                                                                     |

## 2. Luồng chương trình

1. Tạo đối tượng Reader: current = "A100", back là deque(maxlen=5), forward là list rỗng
2. In menu chính và nhận lựa chọn
3. Dùng match case để gọi đúng chức năng:
   - Mở bài: gọi visit(reader, mã_bài)
   - Quay lại: gọi go_back(reader)
   - Tiến tới: gọi go_forward(reader)
   - Xem lịch sử: vào menu phụ, gọi history(reader, "back") hoặc history(reader, "forward")
4. Nếu hàm nghiệp vụ phát sinh ValueError, bắt lỗi và in Lỗi: <nội dung lỗi>. Không kết thúc chương trình
5. Nếu lựa chọn là 6, in thông báo thoát và dừng vòng lặp. Các lựa chọn khác quay lại bước 2

### Mã giả cho các thao tác chính

text
visit(reader, text):
    code = check_code(text)
    nếu code == reader.current: báo lỗi
    thêm reader.current vào reader.back
    reader.current = code
    xóa toàn bộ reader.forward
    trả về reader.current

go_back(reader):
    nếu reader.back rỗng: báo lỗi
    thêm reader.current vào reader.forward
    reader.current = lấy và xóa phần tử cuối reader.back
    trả về reader.current

go_forward(reader):
    nếu reader.forward rỗng: báo lỗi
    thêm reader.current vào reader.back
    reader.current = lấy và xóa phần tử cuối reader.forward
    trả về reader.current

history(reader, which):
    nếu which là "back": trả về bản sao back theo thứ tự đảo ngược
    nếu which là "forward": trả về bản sao forward theo thứ tự đảo ngược
    không sửa hai danh sách gốc

## 3. Trạng thái sau từng thao tác

Quy ước: back hiển thị từ bài cũ đến bài mới; forward hiển thị từ đáy đến đỉnh ngăn xếp. Trong bảng, dấu — nghĩa là danh sách rỗng

| Thao tác                                      | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
| ---------------------------------------------- | ------- | ------------------ | ------------------------- |
| Ban đầu                                      | A100    | —                 | —                        |
| Chọn Quay lại khi chưa có lịch sử (lỗi) | A100    | —                 | —                        |
| Mở a201                                       | A201    | A100               | —                        |
| Mở A202                                       | A202    | A100, A201         | —                        |
| Mở lại A202 (lỗi)                           | A202    | A100, A201         | —                        |

Ví dụ minh họa các bẫy tiếp theo:

| Thao tác                              | current | back (cũ -> mới)           | forward (đáy -> đỉnh) |
| -------------------------------------- | ------- | ---------------------------- | ------------------------- |
| Quay lại                              | A201    | A100                         | A202                      |
| Mở bài mới A203 sau khi quay lại   | A203    | A100, A201                   | —                        |
| Mở tiếp A204, A205, A206, A207, A208 | A208    | A203, A204, A205, A206, A207 | —                        |

- Sau khi quay lại rồi mở bài mới, forward bị xóa sạch nên không thể tiến tới nhánh bài cũ
- Khi back đã có 5 phần tử, thêm bài mới sẽ làm phần tử cũ nhất tự rơi ra. Bài vừa đọc được thêm vào cuối nên vẫn được giữ
- back.pop() lấy bài gần nhất để quay lại. forward.pop() lấy bài vừa rời đi để tiến tới
- Xem lịch sử chỉ tạo list mới theo thứ tự đảo ngược, không lấy hoặc xóa phần tử trong hai cấu trúc gốc

## 4. deque(maxlen) và Big-O

### Vì sao không nên tự xóa phần tử đầu list?

Nếu dùng list và xóa phần tử đầu bằng del list[0] hoặc pop(0), Python phải dịch chuyển các phần tử còn lại sang trái để lấp chỗ trống. Vì vậy thao tác này tốn thời gian O(n). Việc tự kiểm tra độ dài rồi xóa còn làm code dài hơn và dễ xóa nhầm phần tử nếu xử lý sai vị trí

### deque(maxlen=5) hoạt động thế nào?

deque(maxlen=5) giới hạn tối đa 5 phần tử. Khi deque đã đủ 5 phần tử mà gọi append(x), phần tử ở đầu deque (cũ nhất) tự động bị loại bỏ, còn x được thêm vào cuối. Do đó bài vừa đọc luôn nằm ở cuối và được giữ lại. Không cần tự viết lệnh xóa phần tử cũ

### Độ phức tạp

| Thao tác          | Cấu trúc | Big-O            | Giải thích                                                                            |
| ------------------ | ---------- | ---------------- | --------------------------------------------------------------------------------------- |
| back.append(x)     | deque      | O(1)             | Thêm cuối; nếu đầy thì tự bỏ đầu                                              |
| back.pop()         | deque      | O(1)             | Lấy và xóa phần tử cuối                                                           |
| forward.append(x)  | list       | O(1) trung bình | Thêm phần tử vào cuối list                                                         |
| forward.pop()      | list       | O(1)             | Lấy và xóa phần tử cuối list                                                      |
| forward.clear()    | list       | O(n)             | Xóa các phần tử đang có                                                           |
| history(...)       | deque/list | O(n)             | Tạo danh sách theo thứ tự đảo ngược để hiển thị, không sửa dữ liệu gốc |
| Kiểm tra mã bài | chuỗi     | O(1)             | Mã có độ dài cố định 4 ký tự                                                  |

Kết luận: deque(maxlen=5) phù hợp để lưu tối đa 5 bài quay lại gần nhất; list phù hợp làm ngăn xếp forward vì thao tác append() và pop() ở cuối đơn giản, nhanh
