# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1.Xem lich sử và tích điểm | không có kiểu dữ liệu| kết quả in ra in điểm và lịch sử những lần mình xem điểm | lịch sử rỗng , không có dữ liệu |
|2.Thêm hóa đơn | kiểu dữ int  | in đã thêm hóa đơn thành công    |số tiền ko hợp lệ , phải là số nguyên không âm   |
|3.Đếm hóa đơn lớn hơn   | str - int   | số các hóa đơn lớn hơn   | Không tìm thấy hóa đơn hợp lệ  |
|4.Hóa đơn lớn nhất | 0 | số các hóa đơn lớn nhất là | chưa có hóa đơn nào |
## 2. Luồng chương trình
Luồng chương trình
1. Khởi tạo danh sách hóa đơn ban đầu SAMPLE_BILLS.
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn của người dùng.
4. Kiểm tra lựa chọn:
   - Chọn 1: In lịch sử hóa đơn, tính tổng điểm bằng total_points() và xác định hạng bằng tier().
   - Chọn 2: Nhập số tiền, kiểm tra hợp lệ, thêm vào cuối danh sách và tính lại tổng điểm.
   - Chọn 3: Nhập ngưỡng, kiểm tra hợp lệ, gọi count_big() để đếm hóa đơn đạt ngưỡng.
   - Chọn 4: Gọi largest() để tìm hóa đơn lớn nhất.
   - Chọn 5: In lời cảm ơn và kết thúc chương trình.
5. Nếu nhập sai dữ liệu, in thông báo lỗi và tiếp tục chương trình.
6. Nếu nhập sai lựa chọn menu, in thông báo không hợp lệ và yêu cầu nhập lại.
7. Sau mỗi chức năng, quay lại menu chính cho đến khi người dùng chọn thoát.
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points |Danh sách rỗng trả về 0  |	Lấy điểm hóa đơn đầu tiên (bills[0] // 10000) cộng với kết quả total_points(bills[1:]) |Mỗi lần gọi danh sách giảm 1 phần tử, đến khi rỗng thì dừng |
| count_big |Danh sách rỗng trả về 0  |Kiểm tra hóa đơn đầu tiên có lớn hơn hoặc bằng ngưỡng không, cộng 1 hoặc 0 với kết quả count_big(bills[1:], threshold) | mỗi lần gọi bỏ đi 1 hóa đơn đến khi danh sách rỗng thì dừng|
| largest |Danh sách rỗng trả về None, danh sách có 1 phần tử trả về phần tử đó |Tìm giá trị lớn nhất của phần còn lại rồi so sánh với phần tử đầu tiên | Danh sách giảm dần cho đến khi chỉ còn 1 phần tử hoặc rỗng|

Chuỗi lời gọi của total_points([45000, 120000, 59000]):
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21
## 4. Hội viên có 5.000 hóa đơn
- Mỗi lần gọi đệ quy, danh sách giảm đi một phần tử.
- Với 5.000 hóa đơn, các hàm cần khoảng 5.000 mức gọi đệ quy.
- Python có giới hạn độ sâu đệ quy mặc định khoảng 1.000 mức.
- Vì vậy, cả ba hàm total_points, count_big và largest có thể gặp lỗi RecursionError.
- Nguyên nhân là số lần gọi hàm lồng nhau vượt quá giới hạn đệ quy của Python.
- Trong thực tế, nên sử dụng vòng lặp hoặc phương pháp xử lý khác để làm việc với danh sách lớn. Tuy nhiên, trong bài tập này vẫn phải sử dụng đệ quy theo yêu cầu.
