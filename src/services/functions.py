#operations 
def operations_selection(operation):
    operations = {
        1: "Addition",
        2: "Subtraction",
        3: "Multiplication",
        4: "Division"
    }
    if operation in operations:
        print(f"You selected {operations[operation]}")
        return operations[operation]
    else:
        return "Invalid operation"