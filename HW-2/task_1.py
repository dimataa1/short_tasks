def reverse_array(arr):
    """
    Reverses the given array – the first element becomes last, the second becomes second-to-last, etc.
    (Easiest solution using slicing, no iteration)
    """
    return arr[::-1]


arr = [1, 2, 3, 4]
reversed_arr = reverse_array(arr)
print(reversed_arr)  # expected output: [4, 3, 2, 1]


def reverse_array_with_loop(arr):
    """
    Reverses the given array – the first element becomes last, the second becomes second-to-last, etc.
    Reverses the array using a loop (manual iteration).
    """
    reversed_arr = []

    for i in range(len(arr) - 1, -1, -1): # Loop from the last element to the first and append each to a new list

        reversed_arr.append(arr[i])

    return reversed_arr


arr = [1, 2, 3, 4]
reversed_arr = reverse_array_with_loop(arr)
print(reversed_arr)  # expected output: [4, 3, 2, 1]


def reverse_arr(arr):
    arr.reverse()

arr = [1, 2, 3, 4]
print(reverse_array(arr))