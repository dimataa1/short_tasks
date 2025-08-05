#->
def top_k_largest_elements_2(arr, k):
    '''
    Works with unsorted input
    '''
    array_len = len(arr)

    if not isinstance(arr, list) or not isinstance(k, int) or k <= 0:
        raise ValueError("First parameter must be a list/array of numbers, the second an integer greater than 0")
    if array_len == 0:
        raise ValueError("Input array must not be empty")

    unique_numbers = []
    for num in arr:
        if num not in unique_numbers:
            unique_numbers.append(num)

    n = len(unique_numbers)

    # Sort
    for i in range(n):
        for j in range(i + 1, n):
            if unique_numbers[i] < unique_numbers[j]:
                unique_numbers[i], unique_numbers[j] = unique_numbers[j], unique_numbers[i]

    return unique_numbers[:k]

#->
def top_k_largest_elements_3(arr, k):
    '''
    Easiest solution with built-in methods 
    '''
    array_len = len(arr)
    if not isinstance(arr, list) or not isinstance(k, int) or k <= 0:
        raise ValueError("First parameter must be a list/array of numbers, the second an integer greater than 0")
    if array_len == 0:
        raise ValueError("Input array must not be empty")
    
    unique_numbers = set(arr)
    sorted_unique = sorted(unique_numbers, reverse=True)  #desc sort

    return sorted_unique[:k]

def top_k_largest_elements(arr, k):
    '''
    Works only with sorted input!!
    Takes an array of ints and returns the k largest unique values,
    without sorting the original array in the first place.
    '''
    array_len = len(arr)

    if not isinstance(arr, list) or not isinstance(k, int) or k <= 0:
        raise ValueError("First parameter must be a list/array of numbers, the second an integer greater than 0")
    if array_len == 0:
        raise ValueError("Input array must not be empty")
    
    unique_numbers = []
    first_el = arr[0]
    unique_numbers.append(first_el) 
    last_checked =  first_el
    
    for num in arr[1:]: 
        if num != last_checked:
            unique_numbers.append(num)
            last_checked = num

    n = len(unique_numbers)

    if k > n:
        raise ValueError(f"k cannot be greater than the number of unique elements ({n})")

    # Bubble sort 
    for i in range(n):
        for j in range(0, n - i - 1):
            if unique_numbers[j] < unique_numbers[j + 1]:
                unique_numbers[j], unique_numbers[j + 1] = unique_numbers[j + 1], unique_numbers[j]

    return unique_numbers[:k]

def top_k_largest_elements_4(arr, k):
    array_len = len(arr)

    if not isinstance(arr, list) or not isinstance(k, int) or k <= 0:
        raise ValueError("First parameter must be a list/array of numbers, the second an integer greater than 0")
    if array_len == 0:
        raise ValueError("Input array must not be empty")

    top_k = []

    for num in arr:
        if num in top_k:
            continue
        i = 0
        while i < len(top_k) and top_k[i] > num:
            i += 1
        if i < k:
            top_k.insert(i, num)
            if len(top_k) > k:
                top_k.pop()

    return top_k


# Manual tests (no loops)
test1 = ([1, 8, 0, 6, 3], 3)                # expected -> [8, 6, 3]
test2 = ([5, 5, 4, 4, 3, 3, 2, 1], 4)       # expected -> [5, 4, 3, 2]
test3 = ([-10, -5, -3, -1, -1], 2)          # expected -> [-1, -3]
test4 = ([1, 2, 4], 0)                       # expected -> ValueError

# top_k_largest_elements_2
print(top_k_largest_elements_2(*test1))
print(top_k_largest_elements_2(*test2))
print(top_k_largest_elements_2(*test3))
#print(top_k_largest_elements_2(*test4))  # uncomment to see ValueError

# top_k_largest_elements_3
print(top_k_largest_elements_3(*test1))
print(top_k_largest_elements_3(*test2))
print(top_k_largest_elements_3(*test3))
#print(top_k_largest_elements_3(*test4))  # uncomment to see ValueError

# top_k_largest_elements (works only with sorted input!)
print(top_k_largest_elements([1, 3, 8, 16, 16, 16, 16, 20], 3))  # sorted input example
print(top_k_largest_elements([0, 3, 6, 8, 10], 3))              # sorted input example
#print(top_k_largest_elements(*test4))  # uncomment to see ValueError

# top_k_largest_elements_4
print(top_k_largest_elements_4(*test1))
print(top_k_largest_elements_4(*test2))
print(top_k_largest_elements_4(*test3))
#print(top_k_largest_elements_4(*test4))  # uncomment to see ValueError
