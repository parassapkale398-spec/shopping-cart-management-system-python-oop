from datetime import datetime


class Product:
    def __init__(self, product_id, product_name, price, category):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price
        self.category = category

    def display_product(self):
        print(f"{self.product_id:<10}{self.product_name:<15}{self.price:<10}{self.category:<15}")


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def calculate_item_total(self):
        return self.product.price * self.quantity


class ShoppingCart:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.products = []
        self.cart_items = []

    def add_store_product(self, product):
        self.products.append(product)

    def display_all_products(self):
        if not self.products:
            print("\nNo products available in store.")
            return

        print("\n---------------- Available Products ----------------")
        print(f"{'ID':<10}{'Name':<15}{'Price':<10}{'Category':<15}")
        print("-" * 55)
        for product in self.products:
            product.display_product()

    def find_product_by_id(self, product_id):
        for product in self.products:
            if product.product_id == product_id:
                return product
        return None

    def add_product_to_cart(self, product_id, quantity):
        product = self.find_product_by_id(product_id)
        if product is None:
            print("Product not found!")
            return

        for item in self.cart_items:
            if item.product.product_id == product_id:
                item.quantity += quantity
                print(f"{product.product_name} quantity updated in cart.")
                return

        self.cart_items.append(CartItem(product, quantity))
        print(f"{product.product_name} added to cart successfully.")

    def remove_product_from_cart(self, product_id):
        for item in self.cart_items:
            if item.product.product_id == product_id:
                self.cart_items.remove(item)
                print(f"{item.product.product_name} removed from cart.")
                return
        print("Product not found in cart.")

    def update_quantity(self, product_id, new_quantity):
        for item in self.cart_items:
            if item.product.product_id == product_id:
                if new_quantity == 0:
                    self.cart_items.remove(item)
                    print(f"{item.product.product_name} removed from cart because quantity became 0.")
                else:
                    item.quantity = new_quantity
                    print(f"Quantity of {item.product.product_name} updated successfully.")
                return
        print("Product not found in cart.")

    def view_cart(self):
        if not self.cart_items:
            print("\nCart is empty.")
            return

        print("\n---------------- Shopping Cart ----------------")
        print(f"{'ID':<10}{'Name':<15}{'Price':<10}{'Qty':<10}{'Total':<10}")
        print("-" * 60)
        for item in self.cart_items:
            print(f"{item.product.product_id:<10}{item.product.product_name:<15}{item.product.price:<10}{item.quantity:<10}{item.calculate_item_total():<10}")

    def calculate_total(self):
        total = 0
        for item in self.cart_items:
            total += item.calculate_item_total()
        return total

    def apply_discount(self, total):
        if total > 50000:
            return total * 0.15
        elif total > 10000:
            return total * 0.10
        else:
            return 0

    def generate_invoice(self):
        if not self.cart_items:
            print("\nCart is empty. No invoice generated.")
            return

        invoice_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        print("\n================ FINAL INVOICE ================")
        print(f"Customer Name : {self.customer_name}")
        print(f"Date & Time   : {invoice_time}")
        print("-" * 60)
        print(f"{'ID':<10}{'Name':<15}{'Price':<10}{'Qty':<10}{'Total':<10}")
        print("-" * 60)

        for item in self.cart_items:
            print(f"{item.product.product_id:<10}{item.product.product_name:<15}{item.product.price:<10}{item.quantity:<10}{item.calculate_item_total():<10}")

        subtotal = self.calculate_total()
        discount = self.apply_discount(subtotal)
        final_amount = subtotal - discount

        print("-" * 60)
        print(f"Subtotal       : ₹{subtotal}")
        print(f"Discount       : ₹{discount}")
        print(f"Final Amount   : ₹{final_amount}")
        print("=" * 60)


try:
    customer_name = input("Enter Customer Name: ")
    cart = ShoppingCart(customer_name)

    cart.add_store_product(Product(101, "Laptop", 50000, "Electronics"))
    cart.add_store_product(Product(102, "Mouse", 500, "Accessories"))
    cart.add_store_product(Product(103, "Keyboard", 1500, "Accessories"))
    cart.add_store_product(Product(104, "Monitor", 12000, "Electronics"))
    cart.add_store_product(Product(105, "Headphone", 2000, "Accessories"))

    while True:
        print("\n========== SHOPPING CART MENU ==========")
        print("1. Display Products")
        print("2. Add Product to Cart")
        print("3. Remove Product from Cart")
        print("4. Update Product Quantity")
        print("5. View Cart")
        print("6. Generate Invoice")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                cart.display_all_products()

            elif choice == 2:
                product_id = int(input("Enter Product ID to add: "))
                quantity = int(input("Enter Quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                else:
                    cart.add_product_to_cart(product_id, quantity)

            elif choice == 3:
                product_id = int(input("Enter Product ID to remove: "))
                cart.remove_product_from_cart(product_id)

            elif choice == 4:
                product_id = int(input("Enter Product ID to update quantity: "))
                quantity = int(input("Enter new quantity: "))

                if quantity < 0:
                    print("Quantity cannot be negative.")
                else:
                    cart.update_quantity(product_id, quantity)

            elif choice == 5:
                cart.view_cart()

            elif choice == 6:
                cart.generate_invoice()

            elif choice == 7:
                print("Thank you for using Shopping Cart System!")
                break

            else:
                print("Invalid choice! Please enter between 1 to 7.")

        except ValueError:
            print("Invalid input! Please enter numbers only.")

except Exception as e:
    print("An error occurred:", e)