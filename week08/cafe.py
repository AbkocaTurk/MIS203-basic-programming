# cafe.py - the classes: MenuItem and Order

# The three allowed categories (a tuple cannot be changed)
CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock

    def can_sell(self, quantity):
        # Quantity must be at least 1 and not more than the stock
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        # Decrease the stock only if the sale is possible
        if self.can_sell(quantity):
            self.stock = self.stock - quantity
            return True
        return False

    def to_line(self):
        # One line for menu.txt
        return (self.code + "|" + self.name + "|" + self.category + "|"
                + format(self.price, ".2f") + "|" + str(self.stock))

    def __str__(self):
        # Text shown by print(item)
        return (self.code + "     " + self.name.ljust(15) + self.category.ljust(9)
                + format(self.price, ">6.2f") + " TRY   stock: " + str(self.stock))


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []  # list of tuples: (code, name, quantity, line_total)

    def add(self, item, quantity):
        # Sell the item; if it works, store one tuple in lines
        if item.sell(quantity):
            line_total = item.price * quantity
            self.lines.append((item.code, item.name, quantity, line_total))
            return True
        return False

    def subtotal(self):
        total = 0.0
        for line in self.lines:
            total = total + line[3]
        return round(total, 2)

    def discount(self):
        # 10% discount if the subtotal is 300 TRY or more
        sub = self.subtotal()
        if sub >= 300:
            return round(sub * 0.10, 2)
        return 0.0

    def total(self):
        return round(self.subtotal() - self.discount(), 2)

    def to_line(self):
        # One line for orders.txt: id|customer|code:qty,code:qty|total
        pairs = ""
        for line in self.lines:
            if pairs != "":
                pairs = pairs + ","
            pairs = pairs + line[0] + ":" + str(line[2])
        return (str(self.order_id) + "|" + self.customer + "|" + pairs + "|"
                + format(self.total(), ".2f"))

    def receipt(self):
        text = "--- Order " + str(self.order_id) + ": " + self.customer + " ---\n"
        for line in self.lines:
            left = str(line[2]) + " x " + line[1]
            text = text + left.ljust(24) + format(line[3], ">6.2f") + " TRY\n"
        text = text + "Subtotal: " + format(self.subtotal(), ".2f") + " TRY\n"
        text = text + "Discount: " + format(self.discount(), ".2f") + " TRY\n"
        text = text + "Total: " + format(self.total(), ".2f") + " TRY"
        return text
