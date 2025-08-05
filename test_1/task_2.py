def remove_duplicates(arr):
    '''
    Remove duplicates preserving order.
    '''
    unique_numbers = []
    
    for num in arr:
        if not unique_numbers:
            unique_numbers.append(num)
            continue
        if num == unique_numbers[-1]:
            continue
        if num not in unique_numbers[:-1]:
            unique_numbers.append(num)

    return unique_numbers


def remove_duplicates_2(arr):
    '''
    Remove duplicates preserving order.
    For each element, checking if it has appeared before using nested loops.
    '''
    unique_numbers = []
    for i in range(len(arr)):
        current = arr[i]
        is_duplicate = False
        for j in range(i):
            if arr[j] == current:
                is_duplicate = True
                break
        if not is_duplicate:
            unique_numbers.append(current)
    return unique_numbers


def remove_duplicates_3(arr):
    '''
    Remove duplicates keeping order using a set
    '''
    seen_nums = set()
    unique_numbers = []
    
    for num in arr:
        if num not in seen_nums:
            seen_nums.add(num)
            unique_numbers.append(num)
    
    return unique_numbers


def remove_duplicates_4(arr):
    '''
    Remove duplicates by sorting by value, 
    then restore original order using stored indices.
    '''
    if not arr:
        return []
    
    indexed_arr = [(num, i) for i, num in enumerate(arr)]
    indexed_arr.sort(key=lambda x: x[0])
    
    unique_values = []
    last_value = None
    for val, idx in indexed_arr:
        if val != last_value:
            unique_values.append((val, idx))
            last_value = val
    
    unique_values.sort(key=lambda x: x[1])
    return [val for val, idx in unique_values]


test1 = [1, 3, 8, 1, 16, 3, 4]        # expected -> [1, 3, 8, 16, 4]
test2 = [1, 1, 2, 2, 3, 3]            # expected -> [1, 2, 3]
test3 = [5, 5, 5, 5, 5]               # expected -> [5]
test4 = [10, 20, 10, 30, 20, 40]     # expected -> [10, 20, 30, 40]

# test1
print(remove_duplicates(test1))    # -> [1, 3, 8, 16, 4]
print(remove_duplicates_2(test1))  # -> [1, 3, 8, 16, 4]
print(remove_duplicates_3(test1))  # -> [1, 3, 8, 16, 4]
print(remove_duplicates_4(test1))  # -> [1, 3, 8, 16, 4]

# test2
print(remove_duplicates(test2))    # -> [1, 2, 3]
print(remove_duplicates_2(test2))  # -> [1, 2, 3]
print(remove_duplicates_3(test2))  # -> [1, 2, 3]
print(remove_duplicates_4(test2))  # -> [1, 2, 3]

# test3
print(remove_duplicates(test3))    # -> [5]
print(remove_duplicates_2(test3))  # -> [5]
print(remove_duplicates_3(test3))  # -> [5]
print(remove_duplicates_4(test3))  # -> [5]

# test4
print(remove_duplicates(test4))    # -> [10, 20, 30, 40]
print(remove_duplicates_2(test4))  # -> [10, 20, 30, 40]
print(remove_duplicates_3(test4))  # -> [10, 20, 30, 40]
print(remove_duplicates_4(test4))  # -> [10, 20, 30, 40]