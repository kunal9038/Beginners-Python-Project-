# converter.py 

'''

Simple Measurement and Temperature Converter
Support multiple conversion pairs and print the menu dynamically.
'''

from typing import Callable, Dict, Tuple

# -------Utility functions (conversions) ------- 
def fahrenheit_to_celsius(f:float) -> float:
    return(f - 32.0) * 5.0 / 9.0 

def  celsius_to_fahrenheit(c:float) -> float:
    return(c * 9.0 / 5.0) + 32

def inches_to_cm(inches:float) -> float:
    return inches * 2.54

def cm_to_inches(cm:float) -> float:
    return cm * 0.393701

def miles_to_km(miles:float) -> float:
    return miles * 1.06934

def km_to_miles(km:float) -> float:
    return km * 0.621371

def pounds_to_kg(pounds:float) -> float:
    return pounds * 0.45359237

def kg_to_pounds(kg:float) -> float:
    return kg * 2.20462


# -------Configuration: the conversion directory --------
# Each entry maps a short entry to the tuple 
# (display name, from unit string, to unit string, function)

conversions : Dict[str,Tuple[str, str, str, Callable[[float], float]]] = {
    "f_to_c": ("fahrenheit -> Celsius", "°F", "°C", fahrenheit_to_celsius),
    "c_to_f": ("Celsius -> fahrenheit", "°C", "°F", celsius_to_fahrenheit),
    "in_to_cm": ("Inches -> Centimeters", "in", "cm", inches_to_cm),
    "cm_to_in": ("Centimeter -> Inches", "cm", "in", cm_to_inches),
    "mi_to_km": ("Miles -> Kilometer", "mi", "km", miles_to_km),
    "km_to_mi": ("Kilometer -> Miles", "km", 'mi', km_to_miles),
    "lb_to_kg": ("Pounds -> Kilogram", "lb", "kg", pounds_to_kg),
    "kg_to_lb": ("Kilogram -> Pounds", "kg", "lb", kg_to_pounds),

}

# -------- Helper: Safe float Pasring -------------
def parse_number(text: str) -> float:

    """
    Parse a number from user input. Accepts comma and whitespace.
    Raises ValueError if invalid.
    """
    cleaned = text.strip().replace(",", "")
    return float(cleaned)

# ------- Helper: print menu -------------
def print_menu():
    print("\n Available Conversions: ")
    keys = list(conversions.keys())
    for i, k in enumerate(keys, start=1):
        name = conversions[k][0]
        print(f"{i}. {name}")
    print(f" {len(keys) + 1}. Quit")

# ---------- Main Interactive Loop -------------
def main():
    print("Measurement & Temperature")
    print("type the number of your choice, then the value to convert.")
    keys = list(conversions.keys())

    while True:
        print_menu()
        choice = input("Choose an option (number): ").strip()

        #Validate choice is an integer
        try:
            idx = int(choice)
        except ValueError:
            print("Enter a valid number eg:(1).")

        if idx == len(keys) + 1:
            print("Goodbye! 👋")
            break

        if not (1 <= idx <= len(keys)):
            print("Choice out of range. Try again.")
            continue

        conv_key = keys[idx - 1]
        display_name, from_unit, to_unit, func = conversions[conv_key]

        #Ask for the numeric value to convert
        value_text = input(f"Enter value in {from_unit}: ").strip()
        try:
            value = parse_number(value_text)
        except ValueError:
            print("Couldn't read that number. Try again (you may use commas, e.g. 1,234.56).")
            continue

        result = func(value)

        # Format the result. Use sensible rounding but show full precision if small/large.
        # We'll show 6 significant digits by default.
        print(f"{value} {from_unit} = {result:.6g} {to_unit}\n")

if __name__ == "__main__":
    main()


    

