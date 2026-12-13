from cafe import CATEGORIES, Order
from storage import (
    MENU_FILE,
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def build_report(menu, orders):
    order_count = len(orders)
    revenue = sum(order[3] for order in orders)
    avg_order = (revenue / order_count) if order_count > 0 else 0.0

    sold_by_code = {}
    sold_by_category = {cat: 0 for cat in CATEGORIES}

    for _order_id, _customer, items_dict, _total in orders:
        for code, qty in items_dict.items():
            sold_by_code[code] = sold_by_code.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                sold_by_category[cat] = sold_by_category.get(cat, 0) + qty

    if sold_by_code:
        best_code = max(sold_by_code, key=lambda c: sold_by_code[c])
        best_qty = sold_by_code[best_code]
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller_text = f"{best_name} ({best_qty})"
    else:
        best_seller_text = "none"

    low_stock_items = [
        f"{item.name} ({item.stock})"
        for item in menu.values()
        if item.stock < 5
    ]
    low_stock_text = ", ".join(low_stock_items) if low_stock_items else "none"

    lines = [
        f"Orders: {order_count}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {avg_order:.2f} TRY",
        f"Best seller: {best_seller_text}",
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        lines.append(f"  {cat}: {sold_by_category.get(cat, 0)}")
    lines.append(f"Low stock: {low_stock_text}")
    return lines


def handle_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    existing_orders = load_orders()
    next_order_id = len(existing_orders) + 1
    order = Order(next_order_id, customer)

    while True:
        raw_code = input("Item code (or done): ").strip()
        if raw_code.lower() == "done":
            break

        code = raw_code.upper()
        if code not in menu:
            print("Unknown code.")
            continue

        qty_str = input("Quantity: ").strip()
        try:
            quantity = int(qty_str)
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not item.sell(quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        line_total = round(item.price * quantity, 2)
        order.lines.append((item.code, item.name, quantity, line_total))
        print(f"Added: {quantity} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def handle_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items_dict, total in orders:
        total_items = sum(items_dict.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def handle_report(menu):
    orders = load_orders()
    lines = build_report(menu, orders)
    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return

    menu = load_menu()
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        cmd = input("menu / order / history / report / quit: ").strip().lower()
        if cmd == "menu":
            for item in menu.values():
                print(item)
        elif cmd == "order":
            handle_order(menu)
        elif cmd == "history":
            handle_history()
        elif cmd == "report":
            handle_report(menu)
        elif cmd == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()