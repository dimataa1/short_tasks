def unshift(arr, value):

    '''
    Adds value at the start of the list.
    '''

    arr.append(None)  # Make space at the end fro the new element  -> [1, 2, 3] → [1, 2, 3, None]

    i = len(arr) - 2  # Start from the second last item, the last real value
    while i >= 0:
        arr[i + 1] = arr[i]  # Shift right
        i -= 1

    arr[0] = value  # Place the new value at index 0


lst = [1, 2, 3, 0, 12]
unshift(lst, 8)
print(lst)  # expected output: [8, 1, 2, 3, 0, 12]
