def unit_converter():
    print("=== Unit Converter (Metric ↔ Imperial) ===")
    
    conversions = {
        '1': ('Length', length_converter),
        '2': ('Weight', weight_converter),
        '3': ('Temperature', temperature_converter),
        '4': ('Volume', volume_converter)
    }
    
    while True:
        print("\nConversion Categories:")
        for key, (name, _) in conversions.items():
            print(f"{key}. {name}")
        print("5. Back to main menu")
        
        choice = input("\nSelect category (1-5): ").strip()
        
        if choice in conversions:
            conversions[choice][1]()
        elif choice == '5':
            break
        else:
            print("Invalid choice")

def length_converter():
    print("\n--- Length Converter ---")
    print("1. Meters ↔ Feet")
    print("2. Kilometers ↔ Miles")
    print("3. Centimeters ↔ Inches")
    
    choice = input("Select conversion: ").strip()
    
    if choice == '1':
        convert_units("meters", "feet", 3.28084, "m", "ft")
    elif choice == '2':
        convert_units("kilometers", "miles", 0.621371, "km", "mi")
    elif choice == '3':
        convert_units("centimeters", "inches", 0.393701, "cm", "in")
    else:
        print("Invalid choice")

def weight_converter():
    print("\n--- Weight Converter ---")
    print("1. Kilograms ↔ Pounds")
    print("2. Grams ↔ Ounces")
    
    choice = input("Select conversion: ").strip()
    
    if choice == '1':
        convert_units("kilograms", "pounds", 2.20462, "kg", "lbs")
    elif choice == '2':
        convert_units("grams", "ounces", 0.035274, "g", "oz")
    else:
        print("Invalid choice")

def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    
    choice = input("Select conversion: ").strip()
    
    try:
        value = float(input("Enter temperature: "))
        
        if choice == '1':
            result = (value * 9/5) + 32
            print(f"{value}°C = {result:.2f}°F")
        elif choice == '2':
            result = (value - 32) * 5/9
            print(f"{value}°F = {result:.2f}°C")
        else:
            print("Invalid choice")
    except ValueError:
        print("Please enter a valid number")

def volume_converter():
    print("\n--- Volume Converter ---")
    print("1. Liters ↔ Gallons")
    print("2. Milliliters ↔ Fluid Ounces")
    
    choice = input("Select conversion: ").strip()
    
    if choice == '1':
        convert_units("liters", "gallons", 0.264172, "L", "gal")
    elif choice == '2':
        convert_units("milliliters", "fluid ounces", 0.033814, "mL", "fl oz")
    else:
        print("Invalid choice")

def convert_units(unit1, unit2, factor, abbrev1, abbrev2):
    print(f"\n1. {unit1.title()} → {unit2.title()}")
    print(f"2. {unit2.title()} → {unit1.title()}")
    
    direction = input("Select direction: ").strip()
    
    try:
        value = float(input(f"Enter value: "))
        
        if direction == '1':
            result = value * factor
            print(f"{value} {abbrev1} = {result:.4f} {abbrev2}")
        elif direction == '2':
            result = value / factor
            print(f"{value} {abbrev2} = {result:.4f} {abbrev1}")
        else:
            print("Invalid direction")
    except ValueError:
        print("Please enter a valid number")
if __name__ == "__main__":
    unit_converter()  # Replace with actual function name