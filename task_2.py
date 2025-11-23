# this is a simple python made calculator

def function_calculator(num1, num2, operation):
    if operation == "add":
        return num1 + num2
    elif operation == "sub":
        return num1 - num2
    elif operation == "mul":
        return num1 * num2
    elif operation == "div":
        return num1 / num2
    elif operation == "mod":
        return num1 % num2
    else:
        return "Invalid operation"
    

# example usage
result = function_calculator(10, 5, "add")
print("The result is: ", result)