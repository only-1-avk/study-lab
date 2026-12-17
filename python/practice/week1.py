# 1. Keep each program in its own clean, separate function
def temp_converter():
    while True:
        choice = input("Enter 'C' for Celsius to Fahrenheit or 'F' for Fahrenheit to Celsius: ").strip().upper()
        if choice == 'C':
            celsius = float(input("Enter temperature in Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            print(f"{celsius}°C is equal to {fahrenheit:.2f}°F")
            break
        elif choice == 'F':
            fahrenheit = float(input("Enter temperature in Fahrenheit: "))
            celsius = (fahrenheit - 32) * 5/9
            print(f"{fahrenheit}°F is equal to {celsius:.2f}°C")
            break
        else:
            print("Invalid input. Please enter 'C' or 'F'.")

def interest_calculator():
    principal = float(input("Enter the principal amount (INR): "))
    rate = float(input("Enter the annual interest rate (%): "))
    time = float(input("Enter the period in years: "))

    si_interest = (principal * rate * time) / 100
    si_total = principal + si_interest

    ci_total = principal * (1 + (rate / 100)) ** time
    compound_interest = ci_total - principal

    print(f"\n--- Results after {time} years ---")
    print(f"Simple Interest:   INR {si_interest:,.2f} (Total Amount: INR {si_total:,.2f})")
    print(f"Compound Interest: INR {compound_interest:,.2f} (Total Amount: INR {ci_total:,.2f})")

def bmi_calculator():
    weight = float(input("Enter the body weight in Kilogram(kg): "))
    height_cm = float(input("Enter the body height in centimeter(cm): "))

    #height conversion and calulcation
    height_mm = height_cm / 100
    bmi = weight / (height_mm ** 2)

    if bmi < 18.5:
        category = "Under Weight"
    elif 18.5 < bmi < 25 :
        category = "normal Weight"
    elif bmi > 25:
        category = "Over Weight"
    else:
        category  = 'Obese'

    print(f"your BMI is {bmi:,.2f} and you lie in {category} Category!")

def even_odd():
    no = int(input("Enter a Whole number: "))

    if no % 2 == 0:
        return "Provided number is even."
    else:
        return "Provided number is odd."

def swap():
    a = input("Enter the first value: ")
    b = input("Enter the second value: ")

    print(f"\nBefore swap a is {a} and b is {b}")

    a,b = b,a

    print(f"\nAfter swap a is {a} and b is {b}")
# --- ADD NEW PROGRAM FUNCTIONS ABOVE THIS LINE ---


# 2. Master menu using a dictionary to map IDs to functions
def week1_practice():
    programs = {
        "1": ("Temperature Converter (C <-> F)", temp_converter),
        "2": ("Simple & Compound Interest", interest_calculator),
        "3": ("BMI Calculator",bmi_calculator),
        "4": ("Even or Odd number checker",even_odd),  
        "5": ("Swap two numbers",swap)
        
        # "3": ("Your Next Program Name", your_next_function),
    }

    while True:
        print("\n--- Week 1 Practice Menu ---")
        # Automatically prints all menu items from the dictionary
        for prog_id, (description, _) in programs.items():
            print(f"{prog_id}: {description}")
        print("0: Exit")

        choice = input("\nPlease enter your program ID: ").strip()

        if choice == "0":
            print("Exiting practice menu. Goodbye!")
            break
        elif choice in programs:
            print() # Blank line for clean spacing
            # Fetch the function from the dictionary and call it with ()
            _, selected_function = programs[choice]
            selected_function()
        else:
            print("Invalid Program ID. Please try again.")

# Start the menu
week1_practice()