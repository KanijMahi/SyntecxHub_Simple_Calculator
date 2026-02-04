#Simple Calculator
def addition(a,b):
    return a + b

def subtraction(a,b):
    return a - b 

def multiplication(a,b):
    return a * b

def division(a,b):
    if b==0:
        raise ZeroDivisionError("can't divide by zero")
    return a / b

def operation(a,b,operator):
    if operator == '+':
        return addition(a,b)
    elif operator == '-':
        return subtraction(a,b)
    elif operator == '*':
        return multiplication(a,b)
    elif operator == '/':
        return division(a,b)
    else:
        raise ValueError("invalid operator.")
    
def get_number(prompt):
    while True:
        try:
            return float (input(prompt))
        except ValueError:
            print("Invalid number. please try again") 
            
def show_menu():
    print("Simple Calculator") 
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Clear")
    print("6. Exit")      
            
def main():
    while True:
       show_menu()
       choice= input("Select an option: ").strip()
       
       if choice == "6":
           print("Goodbye!") 
           break
       
       if choice == "5":
           print("Calculator cleared")
           continue
       
       if choice not in {"4","3","2","1"}:
           print("Invalid option. please try again") 
           continue
       
       num1= get_number("Enter first number: ")
       num2= get_number("Enter second number: ")
       
       operator_map={
           "1" : "+",
           "2" : "-",
           "3" : "*",
           "4" : "/"
       }
       
       operator = operator_map[choice]
       
       try:
           result=operation(num1,num2,operator)
           print(f"Result: {num1} {operator} {num2} = {result}")
       except ZeroDivisionError as e:
           print(f"Error: {e}")
       except ValueError as e:
           print(f"Error: {e}")
           
if __name__ == "__main__":
    main()
           
        
        
        
    