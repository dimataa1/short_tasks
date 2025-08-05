def subarray(arr, start, end=None):
    """
    Returns a new list containing elements from index `start` up to but not including `end`.
    If `end` is not provided, returns elements from `start` to the end of the list.
    """
    if not isinstance(arr, list):
        raise ValueError("First argument must be a list")

    if not isinstance(start, int) or (end is not None and not isinstance(end, int)):
        raise ValueError("Start and end must be integers")


    return arr[start:] if end is None else arr[start:end]


print(subarray([1, 2, 3, 3, 3], 2))       #expected output: → [3, 3, 3]
print(subarray([1, 2, 3, 4, 3], 2, 4))    #expected output: → [3, 4]
print(subarray([1, 2, 3, 4, 5], 1, 3))    #expected output: → [2, 3]



def subarray_2(arr, start, end=None):
    """
    Returns a subarray from index `start` up to but not including `end`.
    If `end` is None, returns from `start` to end of list.
    """
    if not isinstance(arr, list):
        raise ValueError("First argument must be a list")
    if not isinstance(start, int) or (end is not None and not isinstance(end, int)):
        raise ValueError("Start and end must be integers")

    result = []

    # Set end to len(arr) if not provided
    stop = len(arr) if end is None else end

    i = start
    while i < stop and i < len(arr):
        result.append(arr[i])
        i += 1

    return result

print(subarray_2([1, 2, 3, 3, 3], 2))      #expected output: → [3, 3, 3]
print(subarray_2([1, 2, 3, 4, 3], 2, 4))   #expected output: → [3, 4]
