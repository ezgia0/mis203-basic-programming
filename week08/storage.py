from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with MENU_FILE.open("r", encoding="utf-8") as f:
        for line_no, raw_line in enumerate(f, start=1):
            line = raw_line.rstrip("\r\n")
            if not line.strip():
                continue
            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_no}: {line}")
                continue

            code_raw, name, category, price_str, stock_str = parts
            code = code_raw.strip().upper()

            if category not in CATEGORIES:
                print(f"Skipped line {line_no}: {line}")
                continue

            try:
                price = float(price_str)
                stock = int(stock_str)
            except ValueError:
                print(f"Skipped line {line_no}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    with MENU_FILE.open("w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    with ORDERS_FILE.open("a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    if not ORDERS_FILE.exists():
        return []

    orders = []
    with ORDERS_FILE.open("r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue

            order_id = int(parts[0])
            customer = parts[1]
            items_dict = {}
            if parts[2].strip():
                for pair in parts[2].split(","):
                    code, qty_str = pair.split(":")
                    items_dict[code.strip().upper()] = items_dict.get(code.strip().upper(), 0) + int(qty_str)
            total = float(parts[3])
            orders.append((order_id, customer, items_dict, total))
    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    with REPORT_FILE.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")