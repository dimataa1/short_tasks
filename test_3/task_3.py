def remove_duplicates_from_end(arr):
    """
    Removes duplicates from the array by deleting elements only from the end.
    Keeps the first occurrences of elements and removes later duplicates.
   return the new array
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")

    i = 0
    while i < len(arr):
        j = i + 1
        while j < len(arr):
            if arr[j] == arr[i]:
                arr[j] = arr[-1]
                arr.pop()  
            else:
                j += 1
        i += 1
        
    
    

def remove_duplicates_from_end_1(arr):
    """
    Removes duplicates by deleting only from the end of the array.
    Keeps the first occurrences of each number.
    Does not use sets, slices, or advanced built-ins.
    """
    if not isinstance(arr, list):
        raise TypeError("Input must be a list.")
    if not all(isinstance(x, int) for x in arr):
        raise ValueError("All elements must be integers.")
    
    result = []
    already_added = []

    i = len(arr) - 1  # Start from the last element
    while i >= 0:
        current = arr[i]
        found = False

        # check if current element is already in the result list
        for x in already_added:
            if x == current:
                found = True
                break

        if not found:
            already_added.append(current)
        i -= 1

    # reverse the list
    for i in range(len(already_added)-1, -1, -1):
        result.append(already_added[i])

    # copy result back into original array
    for i in range(len(result)):
        arr[i] = result[i]

    # remove extra elements at the end of the array
    while len(arr) > len(result):
        arr.pop()

    return arr

test1 = [3, 12, 5, 12, 8, 5]
test2 = [1, 2, 3, 2, 1]
test3 = [1, 2, 3, 4]
test4 = [9, 9, 9, 9]
test5 = []

print(remove_duplicates_from_end([3, 12, 5, 12, 8, 5]))  # [3, 12, 8, 5]
print(remove_duplicates_from_end([1, 2, 3, 2, 1]))        # [1, 2, 3]
print(remove_duplicates_from_end([1, 2, 3, 4]))           # [1, 2, 3, 4]
print(remove_duplicates_from_end([9, 9, 9, 9]))           # [9]
print(remove_duplicates_from_end([]))                    # []

print(remove_duplicates_from_end_1([3, 12, 5, 12, 8, 5])) # [3, 12, 8, 5]
print(remove_duplicates_from_end_1([1, 2, 3, 2, 1]))      # [1, 2, 3]
print(remove_duplicates_from_end_1([1, 2, 3, 4]))         # [1, 2, 3, 4]
print(remove_duplicates_from_end_1([9, 9, 9, 9]))         # [9]
print(remove_duplicates_from_end_1([]))                  # []

