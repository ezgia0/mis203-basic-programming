items = {
    "K1": {"name": "Keyboard", "price": 25.0, "stock": 8},
    "M1": {"name": "Mouse", "price": 15.0, "stock": 14},
    "H1": {"name": "Headset", "price": 35.0, "stock": 6},
}

while True:
    cmd = input("Command (stock/sell/restock/report/quit): ").strip().lower()
    if cmd == "stock":
        for code, p in items.items():
            print(f"{code}: {p['name']} ({p['stock']})")
    elif cmd == "sell":
        code = input("Code: ").strip()
        qty = int(input("Qty: "))
        if code in items and 0 < qty <= items[code]["stock"]:
            items[code]["stock"] -= qty
            print("Sold.")
        else:
            print("Invalid.")
    elif cmd == "restock":
        code = input("Code: ").strip()
        qty = int(input("Qty: "))
        if code in items and qty > 0:
            items[code]["stock"] += qty
            print("Restocked.")
        else:
            print("Invalid.")
    elif cmd == "report":
        total = 0.0
        for code, p in items.items():
            val = p["price"] * p["stock"]
            total += val
            print(f"{code} | {p['name']} | {p['stock']} | ${val:.2f}")
        print(f"Total Value: ${total:.2f}")
    elif cmd == "quit":
        break
