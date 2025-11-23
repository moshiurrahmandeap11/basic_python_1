# List Sum with args

def list_sum(*args):
    total = 0
    for number in args:
        total += number
    return total

# Example usage
result = list_sum(1,2,3,4,5)
print("The sum is: ", result)