from datetime import datetime
from abc import ABC, abstractmethod



class User:
    def _init(self, userId, name, email, password):   # FIX: _init → _init_
        self.__userId     = userId
        self.__name       = name
        self.__email      = email
        self.__password   = password
        self.__isLoggedIn = False

    def login(self, email, password):
        if self._email == email and self.password == password:   # FIX: self._email → self._email
            self.__isLoggedIn = True
            print(f" Welcome {self.__name}! Login successful.")
        else:
            print(" Invalid email or password!")

    def logout(self):
        if self.__isLoggedIn:
            self.__isLoggedIn = False
            print(f" {self.__name} logged out successfully.")
        else:
            print(" You are not logged in!")

    def viewProfile(self):
        if self.__isLoggedIn:
            print(" ---- User Profile ----")
            print(f"   ID    : {self.__userId}")
            print(f"   Name  : {self.__name}")
            print(f"   Email : {self.__email}")
        else:
            print(" Please login first to view profile!")


#  PRODUCT CLASS

class Product:
    def _init(self, productId, name, price, category, stock):   # FIX: _init → _init_
        self.__productId = productId
        self.__name      = name
        self.__price     = price
        self.__category  = category
        self.__stock     = stock

    def getProductId(self):
        return self.__productId

    def getName(self):
        return self.__name

    def getPrice(self):
        return self.__price

    def getStock(self):
        return self.__stock

    def displayProduct(self):
        print(" ---- Product Details ----")
        print(f"   ID       : {self.__productId}")
        print(f"   Name     : {self.__name}")
        print(f"   Price    : Rs. {self.__price}")
        print(f"   Category : {self.__category}")
        print(f"   Stock    : {self.__stock} items available")
        print("---------------------------")

    def checkStock(self, quantity):
        if self.__stock == 0:
            print(f" '{self.__name}' is OUT OF STOCK!")
            return False
        elif self.__stock >= quantity:
            print(f" '{self._name}' is available. Stock: {self.stock}")   # FIX: self._name → self._name
            return True
        else:
            print(f" Only {self._stock} items left for '{self.name}'!")   # FIX: self._stock → self._stock
            return False

    def reduceStock(self, quantity):
        if self.checkStock(quantity):
            self.__stock -= quantity
            print(f" Stock updated. Remaining: {self.__stock}")
#  CART CLASS

class Cart:
    def _init(self):   # FIX: _init → _init_
        self.__cartItems   = []
        self.__totalAmount = 0

    def addItem(self, product, quantity):
        if product.checkStock(quantity):
            for item in self.__cartItems:
                if item['id'] == product.getProductId():
                    item['quantity'] += quantity
                    item['subtotal'] += product.getPrice() * quantity
                    self.__totalAmount += product.getPrice() * quantity
                    product.reduceStock(quantity)
                    print(f" '{product.getName()}' quantity updated in cart!")
                    return

            cartItem = {
                'id'      : product.getProductId(),
                'name'    : product.getName(),
                'price'   : product.getPrice(),
                'quantity': quantity,
                'subtotal': product.getPrice() * quantity
            }
            self.__cartItems.append(cartItem)
            self.__totalAmount += product.getPrice() * quantity
            product.reduceStock(quantity)
            print(f" '{product.getName()}' added to cart!")

    def removeItem(self, productId):
        for item in self.__cartItems:
            if item['id'] == productId:
                self.__totalAmount -= item['subtotal']
                self.__cartItems.remove(item)
                print(f" '{item['name']}' removed from cart!")
                return
        print(" Product not found in cart!")

    def updateQuantity(self, productId, newQuantity):
        for item in self.__cartItems:
            if item['id'] == productId:
                oldSubtotal      = item['subtotal']
                item['quantity'] = newQuantity
                item['subtotal'] = item['price'] * newQuantity
                self._totalAmount = self.totalAmount - oldSubtotal + item['subtotal']   # FIX: self._totalAmount → self._totalAmount
                print(f" '{item['name']}' quantity updated to {newQuantity}!")
                return
        print(" Product not found in cart!")

    def clearCart(self):
        self.__cartItems   = []
        self.__totalAmount = 0
        print(" Cart cleared successfully!")

    def displayCart(self):
        if not self.__cartItems:
            print(" Cart is empty!")
            return
        print("\n ======= YOUR CART =======")
        print(f"{'No.':<5} {'Product':<20} {'Price':<10} {'Qty':<6} {'Subtotal'}")
        print("-" * 50)
        for i, item in enumerate(self.__cartItems, 1):
            print(f"{i:<5} {item['name']:<20} "
                  f"Rs.{item['price']:<8} "
                  f"{item['quantity']:<6} "
                  f"Rs.{item['subtotal']}")
        print("-" * 50)
        print(f"{' TOTAL AMOUNT:':<42} Rs.{self.__totalAmount}")
        print("=" * 50)

#  ORDER CLASS

class Order:
    __orderCounter = 1000

    def _init(self, user):                                  # FIX: _init → _init_
        self._orderId   = Order.orderCounter                # FIX: self._orderId → self._orderId
        self.__orderDate = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.__status    = "Pending"
        self.__items     = []
        self.__user      = user
        self.__totalBill = 0
        Order.__orderCounter += 1

    def placeOrder(self, cart):
        if not cart.CartcartItems:                          # FIX: cart.Cart_cartItems → cart._Cart_cartItems
            print(" Cart is empty! Add items before placing order.")
            return

        self._items     = cart._Cart_cartItems.copy()        # FIX: name mangling corrected
        self._totalBill = cart._Cart_totalAmount             # FIX: name mangling corrected
        self.__status    = "Confirmed "

        print("\n ======= ORDER PLACED =======")
        print(f"   Order ID   : #{self.__orderId}")
        print(f"   Date       : {self.__orderDate}")
        print(f"   Customer   : {self.__user}")
        print(f"   Status     : {self.__status}")
        print("\n    Items Ordered:")
        print(f"   {'Product':<20} {'Qty':<6} {'Subtotal'}")
        print("   " + "-" * 38)
        for item in self.__items:
            print(f"   {item['name']:<20} "
                  f"{item['quantity']:<6} "
                  f"Rs.{item['subtotal']}")
        print("   " + "-" * 38)
        print(f"    Total Bill : Rs.{self.__totalBill}")
        print("=" * 35)

        cart.clearCart()

    def cancelOrder(self):
        if self.__status == "Delivered ":
            print(" Cannot cancel! Order already delivered.")
        elif self.__status == "Cancelled ":
            print(" Order is already cancelled!")
        else:
            self.__status = "Cancelled "
            print(f"\n Order #{self.__orderId} has been CANCELLED!")
            print(f"   Your refund will be processed shortly. ")

    def trackOrder(self):
        print(f"\n ======= ORDER TRACKING =======")
        print(f"   Order ID : #{self.__orderId}")
        print(f"   Date     : {self.__orderDate}")
        print(f"   Customer : {self.__user}")
        print(f"   Status   : {self.__status}")
        print(f"\n    Tracking Status:")

        steps = [
            "Order Placed   ",
            "Confirmed      ",
            "Packed         ",
            "Shipped        ",
            "Out for Delivery ",
            "Delivered      "
        ]

        if self.__status == "Cancelled ":
            print("    This order was cancelled!")
        else:
            for i, step in enumerate(steps):
                if i <= 1:
                    print(f"    {step}")
                else:
                    print(f"    {step}")

        print("=" * 35)

    def getOrderId(self):
        return self.__orderId

    def getStatus(self):
        return self.__status


#  ABSTRACT PAYMENT CLASS

class Payment(ABC):
    def _init(self, amount):                # FIX: _init → _init_
        self.__amount        = amount
        self.__paymentStatus = "Pending"

    def getAmount(self):
        return self.__amount

    def getStatus(self):
        return self.__paymentStatus

    def setStatus(self, status):
        self.__paymentStatus = status

    @abstractmethod
    def processPayment(self):
        pass

    def displayReceipt(self):
        print("\n ======= PAYMENT RECEIPT =======")
        print(f"   Amount  : Rs.{self.__amount}")
        print(f"   Status  : {self.__paymentStatus}")
        print("=" * 35)


#  CASH PAYMENT CLASS
class CashPayment(Payment):
    def _init(self, amount, cashGiven):     # FIX: _init → _init_
        super()._init(amount)               # FIX: super()._init → super()._init_
        self.__cashGiven = cashGiven

    def processPayment(self):
        print("\n ======= CASH PAYMENT =======")
        if self.__cashGiven >= self.getAmount():
            change = self.__cashGiven - self.getAmount()
            self.setStatus("Paid ")
            print(f"   Amount Due  : Rs.{self.getAmount()}")
            print(f"   Cash Given  : Rs.{self.__cashGiven}")
            print(f"   Change Back : Rs.{change}")
            print(f"   Status      : {self.getStatus()}")
            print("=" * 35)
        else:
            self.setStatus("Failed ")
            shortage = self.getAmount() - self.__cashGiven
            print(f"    Insufficient Cash!")
            print(f"   Short by : Rs.{shortage}")
            print(f"   Status   : {self.getStatus()}")
            print("=" * 35)


#  CARD PAYMENT CLASS

class CardPayment(Payment):
    def _init(self, amount, cardNumber, cardHolder, expiryDate, cvv):   # FIX: _init → _init_
        super()._init(amount)                                            # FIX: super()._init → super()._init_
        self.__cardNumber = cardNumber
        self.__cardHolder = cardHolder
        self.__expiryDate = expiryDate
        self.__cvv        = cvv

    def __validateCard(self):
        if len(str(self._cardNumber)) == 16 and len(str(self.cvv)) == 3:   # FIX: self._cardNumber → self._cardNumber
            return True
        return False

    def __maskCard(self):
        cardStr = str(self.__cardNumber)
        return "* * ** " + cardStr[-4:]

    def processPayment(self):
        print("\n ======= CARD PAYMENT =======")
        if self.__validateCard():
            self.setStatus("Paid ")
            print(f"   Card Holder : {self.__cardHolder}")
            print(f"   Card Number : {self.__maskCard()}")
            print(f"   Expiry Date : {self.__expiryDate}")
            print(f"   Amount Paid : Rs.{self.getAmount()}")
            print(f"   Status      : {self.getStatus()}")
            print("=" * 35)
        else:
            self.setStatus("Failed ")
            print(f"    Invalid Card Details!")
            print(f"   Status : {self.getStatus()}")
            print("=" * 35)


# ==========================================
# 🔷 DISCOUNT CLASS
# ==========================================
class Discount:
    __coupons = {
        "HAMZA10" : 10,
        "SAVE20"  : 20,
        "FLAT50"  : 50,
        "WELCOME5": 5,
        "EID25"   : 25,
    }

    def _init(self, couponCode):            # FIX: _init → _init_
        self.__couponCode      = couponCode.upper()
        self.__discountPercent = 0
        self.__isValid         = False
        self.__discountAmount  = 0
        self.__finalAmount     = 0

    def validateCoupon(self):
        print("\n ======= COUPON VALIDATION =======")
        if self._couponCode in Discount._Discountcoupons:              # FIX: self._couponCode → self.couponCode, Discount.coupons → Discount._Discount_coupons
            self._discountPercent = Discount._Discountcoupons[self._couponCode]   # FIX: same mangling fix
            self.__isValid         = True
            print(f"    Coupon '{self.__couponCode}' is VALID!")
            print(f"   You get {self.__discountPercent}% OFF!")
        else:
            self.__isValid = False
            print(f"    Coupon '{self.__couponCode}' is INVALID!")
            print(f"     Please enter a correct coupon code.")
        print("=" * 38)
        return self.__isValid

    def applyDiscount(self, totalAmount):
        print("\n ======= DISCOUNT SUMMARY =======")
        if not self.__isValid:
            print("     No valid coupon applied!")
            print(f"    Total Amount : Rs.{totalAmount}")
            print("=" * 38)
            return totalAmount

        self._discountAmount = (self.discountPercent / 100) * totalAmount   # FIX: self._discountAmount → self._discountAmount
        self._finalAmount    = totalAmount - self.discountAmount             # FIX: self._finalAmount → self._finalAmount

        print(f"   Coupon Code     : {self.__couponCode}")
        print(f"   Original Amount : Rs.{totalAmount}")
        print(f"   Discount ({self.__discountPercent}%)   : "
              f"- Rs.{self.__discountAmount:.0f}")
        print(f"   {'─' * 30}")
        print(f"    Final Amount  : Rs.{self.__finalAmount:.0f}")
        print("=" * 38)
        return self.__finalAmount

    def getDiscountPercent(self):
        return self.__discountPercent

    def getFinalAmount(self):
        return self.__finalAmount

    def isValid(self):
        return self.__isValid

    @staticmethod
    def showAllCoupons():
        print("\n  ======= AVAILABLE COUPONS =======")
        print(f"   {'Coupon Code':<12} {'Discount'}")
        print("   " + "-" * 25)
        for code, percent in Discount.Discountcoupons.items():   # FIX: Discount.coupons → Discount._Discount_coupons
            print(f"   {code:<12} {percent}% OFF")
        print("=" * 38)

print("=" * 50)
print("            E-COMMERCE SYSTEM TEST")
print("=" * 50)

# --- User ---
print("\n USER TEST:")
user1 = User(101, "Hamza", "hamza@gmail.com", "pass123")
user1.login("hamza@gmail.com", "pass123")
user1.viewProfile()
user1.logout()
user1.viewProfile()

# --- Products ---
print("\n PRODUCT TEST:")
p1 = Product(201, "Samsung Mobile", 45000, "Electronics", 10)
p2 = Product(202, "Nike Shoes",      3500, "Footwear",     2)
p3 = Product(203, "Laptop",         85000, "Electronics",  0)
p1.displayProduct()
p2.displayProduct()
p3.displayProduct()
p1.checkStock(5)
p2.checkStock(5)
p3.checkStock(1)
p1.reduceStock(3)

# --- Cart ---
print("\n CART TEST:")
p1 = Product(201, "Samsung Mobile", 45000, "Electronics", 10)
p2 = Product(202, "Nike Shoes",      3500, "Footwear",     5)
p3 = Product(203, "Headphones",      2000, "Electronics",  8)
cart = Cart()
cart.addItem(p1, 1)
cart.addItem(p2, 2)
cart.addItem(p3, 3)
cart.displayCart()
cart.updateQuantity(202, 4)
cart.displayCart()
cart.removeItem(201)
cart.displayCart()

# --- Order ---
print("\n ORDER TEST:")
p1 = Product(201, "Samsung Mobile", 45000, "Electronics", 10)
p2 = Product(202, "Nike Shoes",      3500, "Footwear",     5)
p3 = Product(203, "Headphones",      2000, "Electronics",  8)
cart = Cart()
cart.addItem(p1, 1)
cart.addItem(p2, 2)
cart.addItem(p3, 1)
cart.displayCart()
order1 = Order("Hamza")
order1.placeOrder(cart)
order1.trackOrder()
order1.cancelOrder()
order1.trackOrder()

# --- Payment ---
print("\n PAYMENT TEST:")
totalBill = 54000
cash = CashPayment(totalBill, 60000)
cash.processPayment()
card = CardPayment(totalBill, 1234567890123456, "Hamza", "12/27", 123)
card.processPayment()

# --- Discount ---
print("\n DISCOUNT TEST:")
Discount.showAllCoupons()
discount = Discount("EID25")
discount.validateCoupon()
discount.applyDiscount(54000)