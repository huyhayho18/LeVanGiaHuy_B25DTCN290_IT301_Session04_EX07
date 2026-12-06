"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def _format_notes(notes):
    """Định dạng danh sách (mệnh giá, số tờ) thành chuỗi mô tả tờ tiền."""
    return ", ".join(f"{count} tờ {money(denom)}" for denom, count in notes)


def _handle_fewest_notes(history):
    """Chức năng 1: Tính phương án ít tờ nhất và lưu lịch sử phiên."""
    raw_amount = input("Số tiền đổi (đồng): ")
    try:
        amount = parse_amount(raw_amount)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    notes = fewest_notes(amount)
    print(f"Đổi: {_format_notes(notes)}")
    history.append((amount, notes))


def _handle_count_ways():
    """Chức năng 2: Chọn giải pháp 1 hoặc 2 và tính số cách đổi."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    solver_choice = input("Chọn giải pháp: ").strip()
    if solver_choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_amount = input("Số tiền đổi (đồng): ")
    try:
        amount = parse_amount(raw_amount)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    if solver_choice == "1":
        ways = count_ways_v1(amount)
    else:
        ways = count_ways_v2(amount)

    print(f"Có {ways} cách đổi {money(amount)}.")


def _handle_history(history):
    """Chức năng 3: In lịch sử đổi trong phiên."""
    if not history:
        print("Chưa có lượt đổi nào.")
        return

    for index, (amount, notes) in enumerate(history, start=1):
        print(f"{index}. Đã đổi: {money(amount)} -> {_format_notes(notes)}")


def _handle_benchmark():
    """Chức năng 4: In bảng đo so sánh hai giải pháp với AMOUNTS."""
    print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for target_amount, v1_ms, v2_ms in benchmark(AMOUNTS, number=1):
        print(f"{money(target_amount)} | {v1_ms:.2f} | {v2_ms:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    session_history = []
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _handle_fewest_notes(session_history)
        elif choice == "2":
            _handle_count_ways()
        elif choice == "3":
            _handle_history(session_history)
        elif choice == "4":
            _handle_benchmark()
        elif choice == "5":
            print("Chúc mừng năm mới! Hẹn gặp lại.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()