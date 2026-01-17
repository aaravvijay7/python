# fake ai set up
print("HEY!")
print("my self kizata ,your new AI assistant")
a=(input("what should i call you:"))
print("hey",a)
print("whats up? how may i assist you today?")
b=(input("may i perform a calculator for you?:"))
z=('no')

print("please!")
print("abhi naya naya hu mai toh karunga",("\N{slightly smiling face}"))
#print("here you go:")
def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def divide(x, y):
    return x / y
def power(x, y):
    return x**y

print("Please select an operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. power")

while True:
    choice = input("Enter choice (1/2/3/4/5): ")

    if choice in ('1', '2', '3', '4','5'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if choice == '1':
            print(num1, "+", num2, "=", add(num1, num2))
        elif choice == '2':
            print(num1, "-", num2, "=", subtract(num1, num2))
        elif choice == '3':
            print(num1, "*", num2, "=", multiply(num1, num2))
        elif choice == '4':
            print(num1, "/", num2, "=", divide(num1, num2))
        elif choice == '5':
            print(num1,'**',num2,"=", power(num1,num2))

        
        
        next_calculation = input("Do you want to do another calculation? (yes/no): ")
        if next_calculation == "no":
            print("BYE!")
            break
        
    else:
        print("Invalid input")
