from collections import Counter

def sort_by_freq(arr):
    """
    Sorts array by frequency descending, then by value ascending.
    Uses manual sorting and frequency counting by sorting the array first,
    then scanning to build frequency list.
    Returns a new sorted list.
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")
        
    n = len(arr)
    arr.sort()
    freq = []

    i = 0
    while i < n:
        el = 1
        while i < n - 1 and arr[i] == arr[i + 1]:
            el += 1
            i += 1
        freq.append((-el, arr[i]))
        i += 1
    
    # Sort freq by count desc, then value asc
    freq.sort()
    
    return [val for count, val in freq for _ in range(-count)]


def sort_by_freq_1(arr):
    """
    Sorts by frequency using a dictionary for frequency counting.
    Decorates each element as (-freq, value) and sorts decorated list.
    Returns a string representation of the sorted elements.
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")

    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    decorated = [(-freq[x], x) for x in arr]
    decorated.sort()

    sorted_arr = [item[1] for item in decorated]
    return ', '.join(str(x) for x in sorted_arr)


def sort_by_frequency_2(arr):
    """
    Uses a frequency dictionary and a manual bubble-sort style nested loop
    to sort the decorated list by frequency descending and value ascending.
    Returns a string representation of the sorted elements.
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")

    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1

    decorated = [[freq[num], num] for num in arr]

    for i in range(len(decorated)):
        for j in range(i + 1, len(decorated)):
            a = decorated[i]
            b = decorated[j]
            # Swap if frequency lower or equal freq but value greater (to sort ascending)
            if a[0] < b[0] or (a[0] == b[0] and a[1] > b[1]):
                decorated[i], decorated[j] = decorated[j], decorated[i]

    result = [item[1] for item in decorated]
    return ', '.join(str(x) for x in result)


def sort_by_frequency_3(arr):
    """
    Uses collections.Counter for frequency counting and sorts in-place
    using a custom key: frequency descending and value ascending.
    Returns the sorted list.
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")

    freq = Counter(arr)
    arr.sort(key=lambda x: (-freq[x], x))
    return arr


arr1 = [2, 3, 5, 3, 7, 9, 5, 3, 7]
arr2 = [2, 1, 2]
arr3 = [2, 1, 2, 1]

print("sort_by_freq:", sort_by_freq(arr1))
print("sort_by_freq_1:", sort_by_freq_1(arr1))
print("sort_by_freq_1 (test 2):", sort_by_freq_1(arr2))
print("sort_by_freq_1 (test 3):", sort_by_freq_1(arr3))
print("sort_by_frequency_2:", sort_by_frequency_2(arr1))
print("sort_by_frequency_2 (test 2):", sort_by_frequency_2(arr2))
print("sort_by_frequency_2 (test 3):", sort_by_frequency_2(arr3))

