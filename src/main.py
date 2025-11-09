from services.functions import operations_selection
print("Python Calculator")
print("--------------------------------")
print("Select the operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("--------------------------------")
operation = int(input("Enter the operation:"))
operations_selection(operation)
print("--------------------------------")
number_of_inputs = int(input("Enter number of inputs:"))

input_number = [0] * number_of_inputs
for i in input_number: 
    i = 0
    calculator_input = []
    print(len(input_number))
    while(i < len(input_number)):
        user_input = int(input(f"Enter {i+1} Number: "))
        i+=1
        calculator_input.append(user_input)
    if(i == len(input_number)):
        print(calculator_input)
        break



    
    





#a = int(input("Enter the first number:"))
#b = int(input("Enter the second number:"))
