def array_remover(arr):
    '''
    Removes and returns the first element of arr without using pop().
    If arr is empty, returns [].
    '''
    if type(arr) is not list:
        raise ValueError("Input should be a list")

    if len(arr) == 0:
        return []

    first_element = arr[0]

    i = 0
    while i < len(arr) - 1:
        arr[i] = arr[i + 1]
        i += 1

    # This slices the list to exclude the last item - it repeats twice because of the last while loop, keep list size correct
    arr[:] = arr[:-1]

    return first_element

lst = [1, 2, 3, 0, 12]
print(array_remover(lst))  # Output: 1
print(lst) # Modified list (currently): [2, 3, 0, 12]


def shift(arr):
    '''
    Returns and removes the first element of the list using pop(0).
    Returns [] if the list is empty.
    '''
    if type(arr) is not list:
        raise ValueError("Input should be a list")

    if len(arr) == 0:
        return []

    return arr.pop(0)


lst = [1, 2, 3, 0, 12]
print(shift(lst))  # 1
print(lst)  # [2, 3, 0, 12]