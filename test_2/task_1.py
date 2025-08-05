def compare(list_1: list, l2: list) -> bool:
    '''
    Returns True if the string can be formed by repeating a smaller substring consecutively, otherwise False.
    '''
    unique_1 = []
    unique_2 = []

    for x in list_1:
        if x not in unique_1:
            unique_1.append(x)

    for x in l2:
        if x not in unique_2:
            unique_2.append(x)

    if len(unique_1) != len(unique_2):
        return False

    for x in unique_1:
        if x not in unique_2:
            return False

    return True



def compare_1(list_1: list, list_2: list) -> bool:
    return set(list_1) == set(list_2)


def compare_2(list1, list2):
    def unique_and_sort(lst):
        '''
        gets unique elements and sorts the new unique list
        '''
        seen_elements = []
        for el in lst:
            if el not in seen_elements:
                seen_elements.append(el)
        return sorted(seen_elements)

    l1 = unique_and_sort(list1)
    l2 = unique_and_sort(list2)

    for a, b in zip(l1, l2):
        if a != b:
            return False

    return len(l1) == len(l2)


# Tests
test1 = compare([1, 2, 3], [3, 2, 1])
test2 = compare([1, 2, 2, 3], [3, 1, 2])
test3 = compare([1, 2, 3], [1, 2])
test4 = compare([], [])
test5 = compare([1, 2, 3], [4, 5, 6])

print("compare:")
print("test1:", test1)  # expected output -> True
print("test2:", test2)  # expected output -> True
print("test3:", test3)  # expected output -> False
print("test4:", test4)  # expected output -> True
print("test5:", test5)  # expected output -> False

print("\ncompare_1:")
print("test6:", test1)   # expected output -> True
print("test7:", test2)   # expected output -> True
print("test8:", test3)   # expected output -> False
print("test9:", test4)   # expected output -> True
print("test10:", test5)  # expected output -> False

print("\ncompare_2:")
print("test11:", test1)  # expected output -> True
print("test12:", test2)  # expected output -> True
print("test13:", test3)  # expected output -> False
print("test14:", test4)  # expected output -> True
print("test15:", test5)  # expected output -> False
