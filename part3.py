import uuid 

class OnlineShop:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.products = []

    def addingItemsToCart(self, customer, product, quantity):
        customer.cart.append({"product": product, "quantity": quantity})

    def checkOut(self, customer):
        if not customer.cart:
            print("Cart is empty!")
            return
        total_price = sum(item["product"].price * item["quantity"] for item in customer.cart)
        order_id = str(uuid.uuid4())[:8]  
        order_record = {
            "order_id": order_id,
            "items": customer.cart.copy(),
            "total_price": total_price
        }
        customer.past_orders.append(order_record)
        customer.cart.clear()
        print(f"Order successful! Order ID: {order_id}")

    def orderTracking(self, customer, order_id):
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print(f"Order ID: {order_id}")
                for item in order["items"]:
                    print(f"- {item['product'].name} x {item['quantity']}")
                print(f"Total: {order['total_price']}")
                return
        print("Order not found.")

class Product:
    def __init__(self, name, description, price, online_shop):
        self.name = name
        self.description = description
        self.price = price
        self.online_shop = online_shop
        online_shop.products.append(self)

class Customer:
    def __init__(self, name, email, address):
        self.name = name
        self.email = email
        self.address = address
        self.cart = []
        self.past_orders = []

# --- ตัวอย่างการทดสอบโปรแกรม ---
shop = OnlineShop("Gadget World", "www.gadgetworld.com")
p1 = Product("Gaming Mouse Pro X", "High DPI mouse", 1500.0, shop)
p2 = Product("Mechanical Keyboard", "RGB keyboard", 3500.0, shop)
customer1 = Customer("John Doe", "john@example.com", "123 Street")

shop.addingItemsToCart(customer1, p1, 2)
shop.addingItemsToCart(customer1, p2, 1)
shop.checkOut(customer1)
shop.orderTracking(customer1, customer1.past_orders[0]["order_id"])