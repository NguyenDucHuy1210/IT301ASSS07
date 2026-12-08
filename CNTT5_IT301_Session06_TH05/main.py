from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark


def show_menu():
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            raw_k = input("Số giao dịch: ").strip()
            try:
                k = int(raw_k) if raw_k.isascii() and raw_k.isdigit() else 0
            except ValueError:
                k = 0
            if k < 1:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                continue

            for tx in latest_first(txs, k):
                print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")

        elif choice == "2":
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")
            try:
                tx = add_tx(txs, content, amount_text)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            raw_n = input("Số phần tử (1-100): ").strip()
            try:
                n = int(raw_n) if raw_n.isascii() and raw_n.isdigit() else 0
            except ValueError:
                n = 0
            if not 1 <= n <= 100:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                continue

            print("số phần tử | getsizeof (byte)")
            for count, size in capacity_steps(n):
                print(f"{count} | {size}")

        elif choice == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for n, slow_ms, fast_ms in benchmark((20000, 40000, 80000), number=1):
                print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()
