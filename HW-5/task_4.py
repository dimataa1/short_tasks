def set_solution(arr1, arr2):

    return set(arr1) == set(arr2)

print(set_solution([1, 1, 2, 3], [1, 2, 2, 2, 3]))  #expected output: → True
print(set_solution([1, 2, 3, 3, 3], [2, 2, 2, 4]))  #expected output: → False


def same_unique_numbers(arr1, arr2):
    i, j = 0, 0
    len1, len2 = len(arr1), len(arr2)

    while i < len1 and j < len2:
        a, b = arr1[i], arr2[j]

        if a != b:
            return False  # unique numbers differ

        # Skip over all duplicates of a in arr1
        while i < len1 and arr1[i] == a:
            i += 1

        # Skip over all duplicates of b in arr2
        while j < len2 and arr2[j] == b:
            j += 1

    # If we go through both arrays, they match
    return i == len1 and j == len2

print(same_unique_numbers([1, 1, 2, 3], [1, 2, 2, 2, 3]))  # True
print(same_unique_numbers([1, 2, 3, 3, 3], [2, 2, 2, 4]))  # False
print(same_unique_numbers([], []))                        # True
