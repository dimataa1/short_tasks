def num_converter(num):
    """
    Converting a number to hexadecimal form
    (using built-in method)
    """
    return hex(num)[2:]  


print(num_converter(5))    # expected output: "5"
print(num_converter(10))   # expected output: "a"
print(num_converter(16))   # expected output: "10"
print(num_converter(255))  # expected output: "ff"


def num_converter_looping(num):
    """
    Converting a number to hexadecimal form without using built-in hex().
    """
    if num == 0:
        return "0"
    
    hex_elements = "0123456789abcdef" # could also be done with dictionary 
    result = ""
    
    while num > 0:
        last_digit = num % 16 #take the last digit 
        result = hex_elements[last_digit] + result
        num = num // 16
    
    return result

print(num_converter_looping(5))    # expected output: "5"
print(num_converter_looping(10))   # expected output: "a"
print(num_converter_looping(16))   # expected output: "10"
print(num_converter_looping(255))  # expected output: "ff"