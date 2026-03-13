import random
import string

def password_generator():
    print("=== Password Generator ===")
    
    while True:
        try:
            length = int(input("Password length (8-50): "))
            if length < 8 or length > 50:
                print("Length must be between 8 and 50")
                continue
            break
        except ValueError:
            print("Please enter a valid number")
    
    # Ask for character types
    use_upper = input("Include uppercase letters? (y/n): ").lower().startswith('y')
    use_lower = input("Include lowercase letters? (y/n): ").lower().startswith('y')
    use_numbers = input("Include numbers? (y/n): ").lower().startswith('y')
    use_symbols = input("Include symbols? (y/n): ").lower().startswith('y')
    
    # Build character set
    chars = ""
    if use_upper:
        chars += string.ascii_uppercase
    if use_lower:
        chars += string.ascii_lowercase
    if use_numbers:
        chars += string.digits
    if use_symbols:
        chars += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    
    if not chars:
        print("Error: Must select at least one character type!")
        return
    
    # Generate password
    password = ''.join(random.choice(chars) for _ in range(length))
    
    print(f"\nGenerated password: {password}")
    print(f"Password strength: {rate_password_strength(password)}")
    
    # Ask if they want another
    if input("\nGenerate another? (y/n): ").lower().startswith('y'):
        password_generator()

def rate_password_strength(password):
    score = 0
    
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        score += 2
    
    if score >= 6:
        return "Strong"
    elif score >= 4:
        return "Medium"
    else:
        return "Weak"

# Main menu to run all programs
def main():
    programs = {
        '4': ('Password Generator', password_generator)
    }
    
    while True:
        print("\n" + "="*30)
        print("Python CLI Tools Collection")
        print("="*30)
        for key, (name, _) in programs.items():
            print(f"{key}. {name}")
        print("5. Exit")
        
        choice = input("\nSelect a program (1-5): ").strip()
        
        if choice in programs:
            print()
            programs[choice][1]()
        elif choice == '5':
            print("Thanks for using the tools!")
            break
        else:
            print("Invalid choice, please try again")

if __name__ == "__main__":
    main()