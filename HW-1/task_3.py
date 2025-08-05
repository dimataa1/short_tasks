
# First apapproach - time complexity
def sort_array_of_numbers(arr):
    """
    Efficient sorting for an array with values from 1 to 5.

    Uses counting sort with O(n) time complexity,
    """

    count = [0] * 5 # We create a list to count the occurrences of each number in the array


    for num in arr:
        count[num - 1] += 1 # get the number of occurrences of each number in the array

    index = 0
    for i in range(5): # loop through every value in asc 
        for _ in range(count[i]):
            arr[index] = i + 1 # Write the number 'count[i]' times
            index += 1 # onto the next number
    
    return ', '.join(str(num) for num in arr)
        
arr = [1, 3, 1, 2, 5, 2, 1, 3]
print(sort_array_of_numbers(arr))

# Seocnd approach - easier to understand

def sort_array_of_numbers_with_func(arr):

    numbers = sorted(arr)  
    return ', '.join(str(num) for num in numbers)

print(sort_array_of_numbers_with_func(arr))