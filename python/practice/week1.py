# Temperature converter (C to F and back) - using input(), float(), f-strings


def celsius_to_fahrenheit():
    choice = input("Enter 'C' for Celsuis to Fahrenheit conversion or 'F' for fahrenheit to Celsius conversion:").strip().upper()
    if choice == 'C':
        celsius = float(input("Enter temperature in celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius}C is eual to {fahrenheit}F")
    elif choice == 'F':
        fahrenheit = float(input("Enter temperature in fahrenheit:"))
        celsius = (fahrenheit - 32) * 5/9
        print(f"{fahrenheit} F is eual to {celsius} C")
    else:
        print("Invalid input. Please enter 'C' or 'F'.")
        return "None"
        
celsius_to_fahrenheit()