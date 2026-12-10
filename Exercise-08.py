DATE_CONST = {"monday", "tuesday", "wednesday", "thursday", 
              "friday", "saturday", "sunday"}
DISCOUNT_CONST = 0.8
DISCOUNT_DAY = "wednesday"
try:
    age = int(input("Enter customer age: "))
    date = input("Enter date: ")
    if age < 0 or date.lower() not in DATE_CONST:
        print("Invalid input.")
    else:
        if age < 6:
            price = 5
        elif 6<= age <= 12:
            price = 8
        elif 13 <= age <= 17:
            price = 10
        elif 18 <= age <= 64:
            price = 15
        else:
            price = 10
        if date.lower() == DISCOUNT_DAY:
            price = price * DISCOUNT_CONST
        print(f"Ticket price: ${price:.2f}")
except ValueError:
    print("Invalid input.")
