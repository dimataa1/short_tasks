def lastIndexOf(arr, searchElement, fromIndex=None):
    """
    Returns the last index of searchElement in arr.
    Returns -1 if element not found.
    """
    if not isinstance(arr, list):
        raise ValueError("First argument must be a list")

    if fromIndex is None:
        i = len(arr) - 1
    elif not isinstance(fromIndex, int):
        raise ValueError("fromIndex must be an integer")
    else:
        # Clamp fromIndex to array bounds
        i = min(fromIndex, len(arr) - 1)

    while i >= 0:
        if arr[i] == searchElement:
            return i  # return immediately on first match
        i -= 1

    return -1

print(lastIndexOf([1, 0, 3, 0, 12], 0)) #expected output: → 3
print(lastIndexOf([1, 0, 3, 0, 12], 0, 2)) #expected output: → 1
print(lastIndexOf([1, 2, 3, 0, 12], 4)) #expected output: → -1
print(lastIndexOf([1, 2, 2, 2, 3], 2)) #expected output: → 3
print(lastIndexOf([], 1)) #expected output: → -1


def lastIndexOf_short_sol(arr, element):

    for i in range(len(arr) - 1, -1, -1):
        if arr[i] == element:
            return i
    return -1

print(lastIndexOf_short_sol([1, 0, 3, 0, 12], 0))  #expected output: → 3


def indexOf(arr, element, fromIndex=0):
    try:
        return arr.index(element, fromIndex)
    except ValueError:
        return -1
    

print(indexOf([1, 0, 3, 0, 12], 0))      #expected output: → 1
print(indexOf([1, 0, 3, 0, 12], 0, 2))   #expected output: → 3
print(indexOf([1, 0, 3, 0, 12], 4))      #expected output: → -1
