# main.py - the program you run: menu and user input
from cafe import CATEGORIES, Order
from storage import load_menu, save_menu, append_order, load_orders, write_report

LOW_STOCK_LIMIT = 5  # products with stock below this are "low stock"


def show_menu(menu):
    for code in menu:
        print(menu[code])


def take_order(menu):
    customer = input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be empty.")
        return
    customer = customer.replace("|", " ")  # "|" would break orders.txt

    order_id = len(load_orders()) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break
        if code not in menu:
            print("Unknown code.")
            continue
        item = menu[code]
        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if quantity < 1:
            print("Quantity must be at least 1.")
        elif not item.can_sell(quantity):
            print("Not enough stock. Available: " + str(item.stock))
        else:
            order.add(item, quantity)
            print("Added: " + str(quantity) + " x " + item.name)

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return
    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if len(orders) == 0:
        print("No orders yet.")
        return
    for order in orders:
        count = 0
        for code in order[2]:
            count = count + order[2][code]
        print(str(order[0]) + " | " + order[1] + " | " + str(count)
              + " items | " + format(order[3], ".2f") + " TRY")


def make_report(menu):
    orders = load_orders()
    revenue = 0.0
    sold = {}  # {code: total quantity}
    by_category = {}  # {category: quantity}
    for category in CATEGORIES:
        by_category[category] = 0

    for order in orders:
        revenue = revenue + order[3]
        for code in order[2]:
            quantity = order[2][code]
            if code in sold:
                sold[code] = sold[code] + quantity
            else:
                sold[code] = quantity
            if code in menu:
                category = menu[code].category
                by_category[category] = by_category[category] + quantity

    average = 0.0
    if len(orders) > 0:
        average = revenue / len(orders)

    # Best seller: the code with the highest total quantity
    best_code = ""
    best_quantity = 0
    for code in sold:
        if sold[code] > best_quantity:
            best_quantity = sold[code]
            best_code = code

    lines = []
    lines.append("Orders: " + str(len(orders)))
    lines.append("Revenue: " + format(revenue, ".2f") + " TRY")
    lines.append("Average order: " + format(average, ".2f") + " TRY")
    if best_code == "":
        lines.append("Best seller: none")
    else:
        best_name = best_code
        if best_code in menu:
            best_name = menu[best_code].name
        lines.append("Best seller: " + best_name + " (" + str(best_quantity) + ")")
    lines.append("Items sold by category:")
    for category in by_category:
        lines.append("  " + category + ": " + str(by_category[category]))

    low = ""
    for code in menu:
        if menu[code].stock < LOW_STOCK_LIMIT:
            if low != "":
                low = low + ", "
            low = low + menu[code].name + " (" + str(menu[code].stock) + ")"
    if low == "":
        low = "none"
    lines.append("Low stock: " + low)

    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    # Stop with a message (no crash) if menu.txt is missing
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return
    print("Campus Cafe Order Desk - " + str(len(menu)) + " items loaded")

    while True:
        print()
        command = input("menu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            show_menu(menu)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
