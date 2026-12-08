"""Nghiệp vụ sao kê tài khoản trên ứng dụng MB Bank.

Lịch sử giao dịch là list, cũ trước mới sau; mỗi giao dịch là [mã, nội dung, số tiền] (số tiền âm là tiền ra).
Sao kê hiển thị mới nhất trước.
"""
import sys
import timeit

SAMPLE = [
    ["MB001", "Lương tháng 10", 15000000], ["MB002", "Tiền điện", -650000], ["MB003", "Chuyển khoản cho mẹ", -2000000],
    ["MB004", "Hoàn tiền Shopee", 120000], ["MB005", "Tiền nhà", -4500000],
]

def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"MB{k + 1:06d}", "Giao dịch", (k % 7 - 3) * 10000] for k in range(n)]


def money(amount):
    """Có sẵn. -650000 -> "-650.000đ", 120000 -> "+120.000đ"."""
    return ("+" if amount > 0 else "-") + f"{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs):
    """Có sẵn. Bản cũ: list mọi giao dịch, mới nhất trước, dựng bằng insert(0, ...)."""
    result = []
    for tx in txs:
        result.insert(0, tx)
    return result


def add_tx(txs, content, amount_text):
    content = content.strip() if isinstance(content, str) else ""
    if not content:
        raise ValueError("Nội dung không được để trống")

    if not isinstance(amount_text, str):
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    raw_amount = amount_text.strip()
    digits = raw_amount[1:] if raw_amount[:1] in ("+", "-") else raw_amount
    if not digits or any(char not in "0123456789" for char in digits):
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    try:
        amount = int(raw_amount)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
    if amount == 0:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    next_number = 1
    for tx in txs:
        code = str(tx[0])
        if code.startswith("MB") and code[2:].isdigit():
            next_number = max(next_number, int(code[2:]) + 1)

    new_tx = [f"MB{next_number:03d}", content, amount]
    txs.append(new_tx)
    return new_tx


def latest_first(txs, k):
    if type(k) is not int or k <= 0:
        return []

    result = []
    index = len(txs) - 1
    stop_index = max(-1, len(txs) - k - 1)

    while index > stop_index:
        result.append(txs[index])
        index -= 1

    return result


def capacity_steps(n):
    data = []
    steps = [(0, sys.getsizeof(data))]
    previous_size = steps[0][1]

    for _ in range(n):
        data.append(0)
        current_size = sys.getsizeof(data)
        if current_size != previous_size:
            steps.append((len(data), current_size))
            previous_size = current_size

    return steps


def benchmark(sizes, number=3):
    rows = []

    for n in sizes:
        txs = make_big_txs(n)
        slow_seconds = timeit.timeit(lambda: statement_slow(txs), number=number) / number
        fast_seconds = timeit.timeit(lambda: latest_first(txs, n), number=number) / number
        rows.append((n, slow_seconds * 1000, fast_seconds * 1000))

    return rows
