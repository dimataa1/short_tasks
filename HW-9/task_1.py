def are_lists_close(list1: list, list2: list) -> bool:
    '''
    Returns True if for every number in each list there exists at least one number
    in the other list that is equal or differs by ±1. Otherwise, returns False.
    '''

    unique_first = sorted(set(list1), reverse=True)
    unique_second = sorted(set(list2), reverse=True)

    plus_one_1 = [n + 1 for n in unique_first]
    minus_one_1 = [n - 1 for n in unique_first]

    combined_1 = set(plus_one_1 + minus_one_1)

    plus_one_2 = [n + 1 for n in unique_second]
    minus_one_2 = [n - 1 for n in unique_second]

    combined_2 = set(plus_one_2+ minus_one_2)

    for n in unique_first:
        if n not in combined_2:
            return False

    for n in unique_second:
        if n not in combined_1:
            return False

    return True

print(are_lists_close([1, 3, 5], [2, 4, 6]))  #expected output -> True
print(are_lists_close([1, 3, 5], [2]))        #expected output -> False
print(are_lists_close([1, 3, 5], [2, 4, 7]))  #expected output -> False



def are_lists_mutually_close(list1, list2):
    '''
    Returns True if for every number in each list there exists at least one number
    in the other list that is equal or differs by ±1. Otherwise, returns False.
    '''
    def has_close(num, lst):
        for x in lst:
            if abs(num - x) <= 1:
                return True
        return False
    
    for num in list1:
        if not has_close(num, list2):
            return False

    for num in list2:
        if not has_close(num, list1):
            return False

    return True


print(are_lists_mutually_close([1, 3, 5], [2, 4, 6]))  #expected output -> True
print(are_lists_mutually_close([1, 3, 5], [2, 4]))     #expected output -> True
print(are_lists_mutually_close([1, 3, 5], [2]))        #expected output -> False
print(are_lists_mutually_close([1, 3, 5], [2, 4, 7]))  #expected output -> False 
