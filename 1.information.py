print("===== Personal Information =====")
name = input("Enter your name: ")
city = input("Enter your city: ")
while True:
    try:
        age = int(input("Enter your age: "))
        break
    except ValueError:
        print("Please enter a number, not characters")
print("===== Your Information =====")
print(f"My name is {name}")
print(f"I am {age} years old.")
print(f"I live in {city}.")
print(f"Next year,I will be {age+1} years old.")