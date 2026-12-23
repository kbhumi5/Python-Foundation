def products_details(name, price, description, how_to_use, reviews):
    product_info = {
        "name": name,
        "price": price,
        "description": description,
        "how_to_use": how_to_use,
        "reviews": reviews
    }
    return product_info

#Products details
products = {

    "c001": products_details(
        "Wireless Earbuds",
        49.99,
        "High-quality wireless earbuds with noise cancellation.",
        "Connect Bluetooth. Magic isn't included.",
        ["Great sound quality!", "Battery life could be better."]
    ),

    "c002": products_details(
        "Smartwatch",
        1999,
        "Feature-packed smartwatch with fitness tracking.",
        "Notifications won't make you popular.",
        ["Love the fitness features!", "Screen is a bit small."]
    ),

    "c003": products_details(
        "Bluetooth Speaker",
        1800,
        "Compact speaker with powerful sound.",
        "Charge the speaker and connect via Bluetooth.",
        ["Excellent sound quality!", "Battery lasts long."]
    ),

    "c004": products_details(
        "gaming_mouse",
        2000,
        "Ergonomic gaming mouse with customizable buttons.",
        "Click gently. It's not a punching bag.",
        ["Very responsive!", "A bit pricey for the features."]
    ),

    "c005": products_details(
        "4K_Camera",
        14999,
        "Waterproof action camera with 4K recording.",
        "Charge the camera before using it. Revolutionary concept!",
        ["Great for outdoor adventures!", "Video quality is impressive."]
    ),

    "c006": products_details(
        "Laptop",
        80000,
        "High-performance laptop for work and entertainment.",
        "Open the lid. Yes, that's where the screen is.",
        ["Great performance!", "Battery backup is decent."]
    ),

    "c007": products_details(
        "Smartphone",
        8999.99,
        "Latest smartphone with a high-resolution camera.",
        "Press the power button. It's not decoration.",
        ["Amazing camera!", "Worth the price."]
    )
}
#stock /quantity
inventory ={
    "c001": 50,
    "c002": 30,
    "c003": 25,
    "c004": 40,
    "c005": 20,
    "c006": 15,
    "c007": 35
}


cart = {}

def stars():
    print("*"*20)

def display_name():
    print("Trolley connect")

def logout():
    logout=input("DO u want to leave us")
    if logout=="yes":
        logo=input("sure u want to do this")
        if logo=="yes":
            print("\nYou have been logged out successfully!")
            print("We'll miss your money... we mean, YOU!")
            return True

        else:
            print("\nLogout cancelled. Happy shopping!")
            return False

    else:
        print("\nGreat! Continue shopping with PyKart.")
        return False

def login_message():
    print("Welcome back, professional spender!")

def checkout():

    stars()
    display_name()
    print("ORDER SUMMARY")
    stars()


def product_catalogue():

    stars()
    print("Trolley connect PRODUCT CATALOGUE")
    stars()

    print("\nBrowse things you needed!\n")

    for product_id, product in products.items():

        print("Product ID:", product_id)
        print("Product Name:", product["name"])
        print("Price: ", product["price"])
        stars()

    print("this is all we have for now, more products will be added soon")


#cart_function
def add_to_cart():

    while True:

        product_name = input("\nEnter product name (or type 'back'): ")
        if product_name.lower() == "back":
            break
        found = False

        for product_id, product in products.items():
            if product["name"].lower() == product_name.lower():
                found = True

                print("\nProduct Name:", product["name"])
                print("Price:", product["price"])
                print("Available Quantity:", inventory[product_id])

                quantity = int(input("Enter quantity: "))
                available_quantity = inventory[product_id]

                if product_id in cart:
                    available_quantity = available_quantity - cart[product_id]
                if quantity > 0 and quantity <= available_quantity:
                    if product_id in cart:
                        cart[product_id] = cart[product_id] + quantity
                    else:
                        cart[product_id] = quantity
                    print(f"\n{quantity} {product_name} added to your cart!")
                    print("Your wallet is getting nervous.")

                else:
                    print("Sorry! Not enough stock available.")

                break

        if found == False:
            print("Product not found. Please enter the correct product name.")
        another = input("\nDo you want to add another product? (yes/no): ")
        if another.lower() != "yes":
            break

def cart_view():
    total=0
    stars()
    stars()
    # print("YOUR CART")
    if len(cart)==0:
        print("Your cart is empty.")
        print("u will be starved if u dont buy anything")
    else:
        for product_id, quantity in cart.items():
            product_name=products[product_id]["name"]
            product_price=products[product_id]["price"]

            subtotal=product_price*quantity
            print(f"Prodcuts:{product_name}")
            print(f"Quantity:{quantity}")
            print(f"Price:{product_price}")
            print(f"Subtotal: Rs. {subtotal}")
            total = total + subtotal
            stars()
            print(f"Grand Total: Rs. {total}")

    return total




#WELCOME PAGE
stars()
stars() 
print("WELCOME TO Trolley connect!")
stars()
stars()
About_us = input("Do you want to know about us? (yes/no): ")
if About_us.lower() == "yes":
    are_u_sure = input("Are you sure you want to know about us? (yes/no): ")
    if are_u_sure.lower() == "yes":
        print("\n\nOK FINE!!!!!!\n\n Who are we? \n We're Trolleyconnect, an e-commerce platform built to make shopping easier.We believe in three things:\n 1. Customers are always right. Except when they're clearly not.\n 2. Shopping is therapy. \n 3. Technology makes life easier. Unless you forget your password.\n")
else:
    print("\nGreat! thanks for not wasting our time.\nLet's get you shopping then.\n")




#Login page
print("Back again? We knew you'd miss us.")
user_email =input("Enter your email: ")
user_password = input("Enter your password: ")

if user_email == "admin@example.com" and user_password == "admin123":
    print("Login successful!")
    login_message()
    logout()
    product_catalogue()
    add_to_cart()
    cart_view()
elif user_email == "bhumikelkar@gmail.com" and user_password == "bhumikelkar":
    print("Login successful!")
    login_message()  
    logout()
    product_catalogue()
    add_to_cart()   
    cart_view()
elif user_email == "kelo@gmail.com" and user_password =="kelogmail":
    print("Login successful!")
    login_message()
    logout()
    product_catalogue()
    add_to_cart()
    cart_view()


else:
    print("\n user is not registered plz sign in first")
    print("\n Redirecting to signup page........")
    print("\n New here? Welcome to the spending club.\n Let's get you signed up so you can start shopping\n")

    #signup form


    user_name =input("Username: Choose something you'll remember.")
    mail = input("Enter your mail id")
    phone = input("Enter your phone number: ")  
    address = input("Enter your address: ")
    address2 = input("Enter your address2: ")
    city = input("Enter your city: ")
    pin_code = input("Enter your pin code: ")
    print("\nRegister successful!\n")
    product_catalogue()
    add_to_cart()
    cart_view()

#checkout page
subtotal = cart_view()

if subtotal == 0:
    print("Please add products before checkout.")
else:
    checkout()


coupon = input("coupon code (press Enter to skip): ").strip().lower()

discount = 0
if coupon == "py30" and subtotal >= 5000:
    discount = subtotal * 0.30
    print("Coupon applied: 30% off")
else:
    if coupon == "py30":
        print("py30 needs an order of Rs. 5000 or more")

amount_after_discount = subtotal - discount
if amount_after_discount >= 2999:
    delivery = 0
else:
    delivery = 30



# Final bill
total = amount_after_discount + delivery

stars()
print("Subtotal : Rs.", subtotal)
print("Discount : Rs.", discount)
print("Delivery : Rs.", delivery)

print("To pay : Rs.", round(total, 2))

print("which payment method do u prefer??\n1.UPI\n2.Netbanking\n3.Card-Credit/Ddebit\n4.Cash Of Delivery\n")
stars()
open_box=input("Would you like Open-Box Delivery???")
if open_box.lower() == "yes":
        delivery_option = "Open-Box Delivery"

else:
        delivery_option = "Regular Delivery"

#order confirmation details
stars()
print("orderconfirm ,wait and relax until your order comes")
stars()

print("Payment Method u selected")
print("Delivery Option:", delivery_option)
print(f"Final Amount: Rs. {total}")
print("\nYour order has been placed successfully!")
print("Thank you for shopping with PyKart.")
print("Your wallet will remember this day.")
logout()




