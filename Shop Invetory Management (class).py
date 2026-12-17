#Name 1: Aldi Pratama Yudha
#NPM 1: 2606897564

#Name 2: Hadid Al Rasyid
#NPM 2: 2606819713

#Name 3: Aldwindra Syarif Azzam
#NPM 3: 2606777963

class Product:
    def __init__(self, pid, name, price, stock, minimum, supplier):
        self.pid = pid
        self.name = name
        self.price = price
        self.stock = stock
        self.minimum = minimum
        self.supplier = supplier

    def sell(self, quantity):
        if quantity <= 0:
            return None
        elif quantity > self.stock:
            return None
        else:
            self.stock -= quantity
            return quantity * self.price

    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity
            return True
        return False

    def needs_restock(self):
        return self.stock <= self.minimum


class Supplier:
    def __init__(self, sid, name, phone):
        self.sid = sid
        self.name = name
        self.phone = phone
        self.products = []

    def add_product(self, pid):
        if pid not in self.products:
            self.products.append(pid)

    def show_info(self):
        return f"{self.name} ({self.phone})"


class Inventory:
    def __init__(self):
        self.products = {}
        self.suppliers = {}
        self.sales = []

    def add_supplier(self, sid, name, phone):
        if sid in self.suppliers:
            return False

        self.suppliers[sid] = Supplier(sid, name, phone)
        return True

    def add_product(self, pid, name, price, stock, minimum, sid):
        if pid in self.products or sid not in self.suppliers:
            return False

        product = Product(pid, name, price, stock, minimum, sid)
        self.products[pid] = product
        self.suppliers[sid].add_product(pid)
        return True

    def record_sale(self, pid, quantity):
        if pid not in self.products:
            return False

        product = self.products[pid]
        total = product.sell(quantity)

        if total is None:
            return False

        self.sales.append((pid, quantity, total))
        return total

    def restock_product(self, pid, quantity):
        if pid not in self.products:
            return False

        return self.products[pid].restock(quantity)

    def low_stock(self):
        return [p for p in self.products.values()
                if p.needs_restock()]
        
def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty!")


def get_number(message, minimum=0):
    while True:
        try:
            value = int(input(message))

            if value >= minimum:
                return value

            print(f"Minimum value is {minimum}.")

        except ValueError:
            print("Enter a valid numbre")


def show_inventory(inventory):
    if not inventory.products:
        print("Inventory is empty!")
    else:
        print("\nID\tName\t\tPrice\tStock\tSupplier")

        for p in inventory.products.values():
            supplier = inventory.suppliers[p.supplier]
            print(f"{p.pid}\t{p.name}\t\t{p.price}\t"
                  f"{p.stock}\t{supplier.name}")

    return len(inventory.products)


def sales_report(sales):
    units = sum(sale[1] for sale in sales)
    revenue = sum(sale[2] for sale in sales)

    return units, revenue
def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("Input cannot be empty!")


def get_number(message, minimum=0):
    while True:
        try:
            value = int(input(message))

            if value >= minimum:
                return value

            print(f"Minimum value is {minimum}.")

        except ValueError:
            print("Please enter a valid number!")


def show_inventory(inventory):
    if not inventory.products:
        print("Inventory is empty!")
    else:
        print("\nID\tName\t\tPrice\tStock\tSupplier")

        for p in inventory.products.values():
            supplier = inventory.suppliers[p.supplier]
            print(f"{p.pid}\t{p.name}\t\t{p.price}\t"
                  f"{p.stock}\t{supplier.name}")

    return len(inventory.products)


def sales_report(sales):
    """Calculate total units sold and revenue."""
    units = sum(sale[1] for sale in sales)
    revenue = sum(sale[2] for sale in sales)

    return units, revenue

def main() :
    inventory = Inventory()
    while True:
        print("\n===== SMALL SHOP INVENTORY =====")
        print("1. Add Supplier")
        print("2. Add Product")
        print("3. View Inventory")
        print("4. Record Sale")
        print("5. Restock Product")
        print("6. Low Stock Alerts")
        print("7. Sales Report")
        print("8. Exit")

        choice = input("Choose: ").strip()

        match choice:

            case "1":
                sid = get_text("Supplier ID: ")
                name = get_text("Supplier name: ")
                phone = get_text("Phone Number: ")

                if inventory.add_supplier(sid, name, phone):
                    print("Supplier registered")
                else:
                    print("Supplier ID already registered")

            case "2":
                pid = get_text("Product ID: ")
                name = get_text("Product name: ")
                price = get_number("Price (Rp): ", 1)
                stock = get_number("Initial stock: ")
                minimum = get_number("Minimum stock: ")
                sid = get_text("Supplier ID: ")

                if inventory.add_product(
                    pid, name, price, stock, minimum, sid
                ):
                    print("Product registered")
                else:
                    print("Either duplicate product ID or supplier not registered/found")

            case "3":
                count = show_inventory(inventory)
                print(f"Total products: {count}")

            case "4":
                pid = get_text("Product ID: ")
                quantity = get_number("Quantity sold: ", 1)

                if pid not in inventory.products:
                    print("Product not found!")

                elif quantity > inventory.products[pid].stock:
                    print("Insufficient stock")

                else:
                    total = inventory.record_sale(pid, quantity)
                    print(f"Sale successful! Total: Rp{total:,}")

            case "5":
                pid = get_text("Product ID: ")
                quantity = get_number("Restock quantity: ", 1)

                if inventory.restock_product(pid, quantity):
                    print("Stock updated ")
                else:
                    print("Product not found!")

            case "6":
                alerts = inventory.low_stock()

                if not alerts:
                    print("All products have sufficient stock")
                else:
                    print("\nLOW STOCK ALERTS")
                    for p in alerts:
                        print(f"{p.name}: {p.stock} remaining "
                              f"(Minimum: {p.minimum})")

            case "7":
                units, revenue = sales_report(inventory.sales)
                print("\n===== SALES REPORT =====")
                print(f"Transactions: {len(inventory.sales)}")
                print(f"Units sold: {units}")
                print(f"Total revenue: Rp{revenue:,}")

            case "8":
                print("Thank you for using the system!")
                break

            case _:
                print("Invalid menu choice!")


if __name__ == "__main__":
    main()

