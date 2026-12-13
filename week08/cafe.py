CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def can_sell(self, quantity):
        return isinstance(quantity, int) and quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return f"{self.code:<4} {self.name:<14} {self.category:<9} {self.price:>6.2f} TRY   stock: {self.stock}"


class Order:
    def __init__(self, order_id, customer):
        self.order_id = int(order_id)
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False
        line_total = round(item.price * quantity, 2)
        self.lines.append((item.code, item.name, quantity, line_total))
        return True

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        sub = self.subtotal()
        if sub >= 300:
            return sub * 0.10
        return 0.0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        grouped = {}
        for code, _name, qty, _line_total in self.lines:
            grouped[code] = grouped.get(code, 0) + qty
        pairs = ",".join(f"{code}:{qty}" for code, qty in grouped.items())
        return f"{self.order_id}|{self.customer}|{pairs}|{self.total():.2f}"

    def receipt(self):
        lines = [f"--- Order {self.order_id}: {self.customer} ---"]
        for _code, name, qty, line_total in self.lines:
            left = f"{qty} x {name}"
            lines.append(f"{left:<18} {line_total:>6.2f} TRY")
        lines.append(f"Subtotal: {self.subtotal():.2f} TRY")
        lines.append(f"Discount: {self.discount():.2f} TRY")
        lines.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(lines)