print("===== SHOPPING RECEIPT =====")
item = input("Enter product name: ")
try:
    price = float(input("Enter price per item: "))
    quantity = int(input("Enter quantity: "))
    cash_received = float(input("Enter cash received: "))
    TAX_CONSTANT = 0.13

    Subtotal = float( price * quantity)
    tax = float(TAX_CONSTANT * Subtotal)
    change = cash_received - (Subtotal + tax)
    if quantity == 0:
        print("Error: Invalid input")
    elif quantity < 0:
        print("Error: Invalid input")
    elif price < 0:
        print("Error: Invalid input")
    elif change < 0:
        print("Error: not enough cash")

    else:
        print("========== RECEIPT ==========")
        print("Product",item)
        print("Price",price)
        print("Quantity",quantity)


        print("-----------------------------")
        print(f"Subtotal {Subtotal:.2f}",)
        print(f"Tax (13%) {tax :.2f}")
        print("Cash Received",cash_received)
        print(f"Change {change:.2f}",)
except ValueError:
    print("Error: Invalid input")
except :
    print("Error: Invalid input")