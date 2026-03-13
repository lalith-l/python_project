# 1. Calculator CLI Tool
def calculator():
    print("=== Simple Calculator ===")
    print("Operations: +, -, *, /, ** (power), % (modulo)")
    print("Type 'quit' to exit\n")
    
    while True:
        try:
            expression = input("Enter calculation: ").strip()
            if expression.lower() == 'quit':
                break
            
            # Basic safety check - only allow numbers and operators
            allowed_chars = '0123456789+-*/.% ()'
            if not all(c in allowed_chars for c in expression):
                print("Error: Invalid characters in expression")
                continue
            
            result = eval(expression)
            print(f"Result: {result}\n")
            
        except ZeroDivisionError:
            print("Error: Division by zero!\n")
        except:
            print("Error: Invalid expression\n")
            # Add this at the very end of your file
if __name__ == "__main__":
    calculator()