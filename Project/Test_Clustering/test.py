#!/usr/bin/env python3
"""
ASCII Calculator System
A fun calculator with ASCII art display and interactive interface
"""

import os
import sys


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def draw_ascii_calculator(operation):
    """Draw an ASCII art representation of a calculator with operation."""
    
    # Calculator frame
    calc_art = f"""
   ╔═══════════════════════╗
   ║  {operation.upper()} CALCULATOR      ║
   ║                       ║
   ╠═══════════════════════╣
   ║                       ║
   ║       DISPLAY         ║
   ║                       ║
   ╠═══════════════════════╣
"""
    return calc_art


def draw_display(value, width=20):
    """Draw the calculator display with value."""
    # Pad and center the value
    padded_value = str(value).zfill(width)
    
    display_art = f"""   ╔═══════════════════════╗
   ║ {padded_value:<{width}}║
   ╚═══════════════════════╝
"""
    return display_art


def draw_buttons():
    """Draw the calculator buttons in ASCII."""
    
    buttons = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["0", ".", "=", "+"]
    ]
    
    button_art = """   ╔═══════════════════════╗
   ║ 7 │ 8 │ 9 │ /          ║
   ╠═══════════════════════╣
   ║ 4 │ 5 │ 6 │ *          ║
   ╠═══════════════════════╣
   ║ 1 │ 2 │ 3 │ -          ║
   ╠═══════════════════════╣
   ║ 0 │ . │ = │ +          ║
   ╚═══════════════════════╝
"""
    return button_art


def draw_keyboard():
    """Draw a keyboard layout in ASCII."""
    
    keyboard_art = """
   ┌─────────────────────────┐
   │  Q W E R T Y U I O P   │
   ├─────────────────────────┤
   │  A S D F G H J K L     │
   ├─────────────────────────┤
   │  Z X C V B N M         │
   └─────────────────────────┘
"""
    return keyboard_art


def get_user_input():
    """Get user input for the calculator."""
    print("\n📟 ASCII Calculator 🖥️")
    print("Type your calculation (e.g., 5 + 3) or 'quit' to exit.")
    
    while True:
        try:
            expression = input("\nEnter expression: ").strip()
            
            if not expression:
                continue
                
            if expression.lower() in ['quit', 'exit', 'q']:
                return "quit"
                
            if expression.lower() == 'help':
                print("""
Available operations:
  + : Addition
  - : Subtraction
  * : Multiplication
  / : Division
  ** : Exponentiation
  % : Modulus
  sqrt(x) : Square root of x
  sin(x), cos(x), tan(x): Trigonometric functions (radians)
  log(x): Logarithm base 10
  ln(x): Natural logarithm
  pi: Pi constant
  e: Euler's number
  clear: Clear current input
  help: Show this help message
  quit/exit/q: Exit the calculator
""")
                continue
                
            return expression
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            return "quit"
        except EOFError:
            print("\n\nExiting...")
            return "quit"


def calculate(expression):
    """Calculate the result of an expression."""
    
    # Replace visual operators with Python operators
    expr = expression.replace('×', '*').replace('÷', '/')
    
    # Handle special functions
    import math
    
    try:
        # Check for sqrt
        if 'sqrt' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('sqrt'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'sqrt({val})', f'math.sqrt({val})')
        
        # Check for trig functions (radians)
        if 'sin' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('sin'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'sin({val})', f'math.sin({val})')
        
        if 'cos' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('cos'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'cos({val})', f'math.cos({val})')
        
        if 'tan' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('tan'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'tan({val})', f'math.tan({val})')
        
        # Check for log and ln
        if 'log' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('log'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'log({val})', f'math.log10({val})')
        
        if 'ln' in expr.lower():
            parts = expr.split()
            for i, part in enumerate(parts):
                if part.lower().startswith('ln'):
                    val = float(parts[i+1])
                    expr = expr.replace(f'ln({val})', f'math.log({val})')
        
        # Handle pi and e
        expr = expr.replace('pi', 'math.pi').replace('e', 'math.e')
        
        # Evaluate the expression safely
        result = eval(expr)
        
        return result
        
    except ZeroDivisionError:
        return "Error: Division by zero"
    except SyntaxError:
        return "Error: Invalid syntax"
    except ValueError as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    """Main function to run the ASCII calculator."""
    
    clear_screen()
    
    print("=" * 50)
    print("       WELCOME TO ASCII CALCULATOR")
    print("=" * 50)
    print("\nThis is a fun calculator with ASCII art display!")
    print("Type 'help' for available operations.")
    print("Type 'quit', 'exit', or 'q' to exit.\n")
    
    while True:
        # Draw the calculator interface
        clear_screen()
        
        operation = "CALC"  # Default operation
        
        try:
            expression = get_user_input()
            
            if expression == "quit":
                print("\nThank you for using ASCII Calculator! 📟")
                break
            
            # Calculate the result
            result = calculate(expression)
            
            # Display the result with ASCII art
            draw_ascii_calculator(operation)
            draw_display(result)
            draw_buttons()
            
            print(f"\nResult: {result}")
            print("\nPress Enter to continue...")
            input()  # Wait for user to press Enter
            
        except Exception as e:
            clear_screen()
            print("Error occurred:", str(e))


if __name__ == "__main__":
    main()