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