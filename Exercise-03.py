print("===== TEMPERATURE CONVERTER =====")
try:
    temp = int(input("Enter temperature "))
    temp_from = input("Convert from ").upper()
    temp_to = input("Convert to ").upper()
    match (temp_from, temp_to):
        case ("C","F"):
            C_temp= temp*1.8 +32
            print(f"your Result: {C_temp}")
        case ("F","C"):
            F_temp = ((temp-32) / 1.8)
            print(f"Your Result: {F_temp}")
        case _,_:
            print("Error: Invalid input")
except ValueError:
    print("Error: Invalid input")
