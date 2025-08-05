def aritmetic_sum(arr):
    """
    Returns a new list where each element is the sum of all previous elements up to the current one (inclusive).
    """
    result = []
    total = 0

    for num in arr:
        total += num
        result.append(total)

    return result


print(aritmetic_sum([1, 3])) # expected output: [1, 4]
print(aritmetic_sum([1, 2, 3])) # expected output: [1, 3, 6]
print(aritmetic_sum([2, -1, 8])) # expected output: [2, 1, 9]
print(aritmetic_sum([1, 3, 5, -6, 10, -12, 15]))


def aritmetic_sum_with_slicing(arr):
    """
    Returns a new list where each element is the sum of all previous elements up to the current one (inclusive),
    using slicing for the summation.
    """
    result = []

    for i in range(len(arr)):
        result.append(sum(arr[:i+1]))

    return result

print(aritmetic_sum_with_slicing([1, 3]))        # Output: [1, 4]
print(aritmetic_sum_with_slicing([1, 2, 3]))     # Output: [1, 3, 6]
print(aritmetic_sum_with_slicing([2, -1, 8]))    # Output: [2, 1, 9]
