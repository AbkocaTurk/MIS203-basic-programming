# storage.py - reading and writing the text files
from pathlib import Path

from cafe import MenuItem, CATEGORIES

# Paths are built from the folder of this file, so it works from any folder
DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    # Returns {code: MenuItem}. Raises FileNotFoundError if menu.txt is missing.
    menu = {}
    file = open(MENU_FILE, "r", encoding="utf-8")
    line_number = 0
    for line in file:
        line_number = line_number + 1
        line = line.strip()
        if line == "":
            continue  # ignore empty lines
        parts = line.split("|")
        if len(parts) != 5:
            print("Skipped line " + str(line_number) + ": " + line)
            continue
        code = parts[0].strip().upper()
        name = parts[1].strip()
        category = parts[2].strip()
        try:
            price = float(parts[3])
            stock = int(parts[4])
        except ValueError:
            print("Skipped line " + str(line_number) + ": " + line)
            continue
        if category not in CATEGORIES or code == "" or name == "" or price < 0 or stock < 0:
            print("Skipped line " + str(line_number) + ": " + line)
            continue
        menu[code] = MenuItem(code, name, category, price, stock)
    file.close()
    return menu


def save_menu(menu):
    # Write all products back (with the new stock)
    file = open(MENU_FILE, "w", encoding="utf-8")
    for code in menu:
        file.write(menu[code].to_line() + "\n")
    file.close()


def append_order(order):
    # "a" adds to the end, so old orders are kept
    DATA.mkdir(exist_ok=True)
    file = open(ORDERS_FILE, "a", encoding="utf-8")
    file.write(order.to_line() + "\n")
    file.close()


def load_orders():
    # Returns a list of tuples: (order_id, customer, items, total)
    orders = []
    if not ORDERS_FILE.exists():
        return orders
    file = open(ORDERS_FILE, "r", encoding="utf-8")
    for line in file:
        line = line.strip()
        if line == "":
            continue
        parts = line.split("|")
        if len(parts) != 4:
            continue  # ignore a broken line
        try:
            order_id = int(parts[0])
            total = float(parts[3])
            items = {}  # {code: quantity}
            if parts[2] != "":
                for pair in parts[2].split(","):
                    pieces = pair.split(":")
                    items[pieces[0]] = int(pieces[1])
        except (ValueError, IndexError):
            continue
        orders.append((order_id, parts[1], items, total))
    file.close()
    return orders


def write_report(lines):
    DATA.mkdir(exist_ok=True)
    file = open(REPORT_FILE, "w", encoding="utf-8")
    for line in lines:
        file.write(line + "\n")
    file.close()
