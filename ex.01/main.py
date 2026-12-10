"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: hiển thị lịch sử và điểm."""
    if not bills:
        print("Chưa có hóa đơn nào.")
    else:
        for i, bill in enumerate(bills, start=1):
            print(f"{i}. {money(bill)}")

    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def count_menu(bills):
    """Chức năng 3: đếm hóa đơn lớn."""
    try:
        threshold = int(input("Nhập ngưỡng tiền (số nguyên dương): "))

        if threshold <= 0:
            print("Ngưỡng phải là số nguyên dương.")
            return

        k = count_big(bills, threshold)
        print(f"Có {k} hóa đơn từ {money(threshold)} trở lên.")

    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            show_history(bills)
        elif choice == "2":
            amount_text = input("Nhập số tiền hóa đơn: ")
            try:
                amount = add_bill(bills, amount_text)
                print(f"Đã thêm hóa đơn: {money(amount)}")
            except ValueError as error:
                print(error)
        elif choice == "3":
            count_menu(bills)
        elif choice == "4":
            result = largest(bills)
            if result is None:
                print("Chưa có hóa đơn nào.")
            else:
                print(f"Hóa đơn lớn nhất: {money(result)}")
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")


if __name__ == "__main__":
    main()