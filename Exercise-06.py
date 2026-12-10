try:    
    score = float(input("Enter your score: "))
    if score < 0 or score > 100:
        print("Error: Invalid input")
    elif score >= 90:
        print("Excellent")
    elif score >= 80:
        print("Very good")
    elif score >= 70:
        print("Good")
    elif score >= 60:
        print("Average")
    elif score >= 0:
        print("Fail")


except ValueError:
    print("Error: Invalid input")
    
