def includes(arr, element):
    '''
    Returns True if element is found in arr, else False.
    '''

    if type(arr) is not list:
        raise ValueError("First item should be a list")
    
    i = 0
    while i < len(arr):
        if arr[i] == element:
            return True
        i += 1
    return False


print(includes([1, 2, 3, 0, 12], 3))  #expected output: True
print(includes([1, 2, 3, 0, 12], 4))  # expected output: False
print(includes(['s', 2, 'b', 0, 12], 'b')) #expected output: True


def includes_from_index(arr, element, fromIndex):
    '''
    Returns True if element is found in arr starting from fromIndex, else False.
    '''
    
    if type(arr) is not list:
        raise ValueError("First item should be a list")

    if not isinstance(fromIndex, int):
        raise ValueError("Start index must be an integer")

    if fromIndex < 0:
        raise ValueError("The start index should be a positive number")
    elif fromIndex >= len(arr):
        return False

    i = fromIndex
    while i < len(arr):
        if arr[i] == element:
            return True
        i += 1
    return False




print(includes_from_index([1, 2, 3, 0, 12], 3, 0))  # expected output: True
print(includes_from_index([1, 2, 3, 0, 12], 1, 3))  # expected output: False
print(includes_from_index([1, 2, 3, 0, 12], 12, 1)) # expected output: True
