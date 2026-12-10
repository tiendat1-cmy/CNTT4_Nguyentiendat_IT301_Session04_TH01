"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    if bills == []:
        return 0

    # Bước đệ quy
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    if bills == []:
        return 0
    # Kiểm tra hóa đơn đầu tiên
    count = 1 if bills[0] >= threshold else 0
    # Bước đệ quy
    return count + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở
    if bills == []:
        return None

    if len(bills) == 1:
        return bills[0]
    rest_largest = largest(bills[1:])
    # So sánh với phần tử đầu tiên
    if bills[0] > rest_largest:
        return bills[0]

    return rest_largest


def add_bill(bills, amount_text):
    error_message = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"

    try:
        # Chuyển dữ liệu nhập thành số nguyên
        amount = int(amount_text)
        # Không chấp nhận chuỗi thập phân hoặc chuỗi không phải số nguyên
        if str(amount) != str(amount_text).strip():
            raise ValueError
        # Kiểm tra giới hạn số tiền
        if amount < 1000 or amount > 5000000:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError(error_message)
    # Chỉ thêm khi dữ liệu hợp lệ
    bills.append(amount)
    return amount


def tier(points):
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"