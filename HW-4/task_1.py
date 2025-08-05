def find_index(arr, element):
    '''
    Return the index of the first occurrence of element in arr,
    or -1 if element is not found.
    '''
    if type(arr) is not list:
        raise ValueError("First item should be a list")
    
    i = 0
    while i < len(arr):
        if arr[i] == element:
            return i
        i = i + 1
    return -1

print(find_index([1, 2, 3, 0, 12], 3))  # expected output → 2
print(find_index([1, 2, 3, 0, 12], 1))  # expected output → 0
print(find_index([1, 2, 3, 0, 12], 4))  # expected output → -1


def find_from_index(arr, element, fromIndex):
    '''
    Return the index of the first occurrence of element in arr,
    starting search from fromIndex.
    '''
    if type(arr) is not list:
        raise ValueError("First item should be a list")

    if not isinstance(fromIndex, int):
        raise ValueError("Start index must be an integer")

    if fromIndex < 0:
        raise ValueError("The start index should be a positive number")
    elif fromIndex >= len(arr):
        return -1  # start index beyond array length means element cannot be found

    i = fromIndex
    while i < len(arr):
        if arr[i] == element:
            return i
        i += 1
    return -1


print(find_from_index([1, 2, 3, 0, 12], 3, 0))  # expected output → 2
print(find_from_index([1, 2, 3, 0, 12], 1, 3))  # expected output → -1
print(find_from_index([1, 2, 3, 0, 12], 12, 1))  # expected output → 4
