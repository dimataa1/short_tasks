def remove_duplicates_sorted(arr):
    '''
    Takes a SORTED array and returns it's unique values/elements
    '''

    if not isinstance(arr, list) or not all(isinstance(x, int) for x in arr):
        raise ValueError("Input should be a sorted list of numbers (integers)")

    if not arr:
        return []

    unique = [arr[0]]  #add the first element
    last = arr[0]

    for num in arr[1:]:
        if num != last:
            unique.append(num)
            last = num

    return unique

print(remove_duplicates_sorted([1, 2, 3, 3, 4, 4, 5]))  # expected output-> [1, 2, 3, 4, 5]
print(remove_duplicates_sorted([1, 1, 1, 2, 2, 3]))     # expected output-> [1, 2, 3]
print(remove_duplicates_sorted([5, 5, 5]))              # expected output-> [5]
print(remove_duplicates_sorted([]))                    # expected output-> []
print(remove_duplicates_sorted([1]))                   # expected output-> [1]


def remove_duplicates_sorted_2(arr):
    if not isinstance(arr, list) or not all(isinstance(x, int) for x in arr):
        raise ValueError("Input should be a sorted list of numbers (integers)")

    if not arr:
        return []
    
    sorted_arr = set(arr)
    
    return ', '.join(str(n) for n in sorted_arr )


print(remove_duplicates_sorted_2([1, 2, 3, 3, 4, 4, 5]))  # expected output-> [1, 2, 3, 4, 5]
print(remove_duplicates_sorted_2([1, 1, 1, 2, 2, 3]))     # expected output-> [1, 2, 3]
print(remove_duplicates_sorted_2([5, 5, 5]))              # expected output-> [5]
