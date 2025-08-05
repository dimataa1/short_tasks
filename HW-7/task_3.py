'''
Original
def union(set1: set, set2: set) -> set:
    return set1 | set2

def intersect(set1: set, set2: set) -> set:
    return set1 & set2

def diff(set1: set, set2: set) -> set:
    return set1 - set2

def symmetrical_diff(set1: set, set2: set) -> set:
    return set1 ^ set2
'''

def union(set1: set, set2: set) -> set:
    result = set(set1)
    for el in set2:
        result.add(el)

    return result

def intersect(set1: set, set2: set) -> set:
    result = set()
    for el in set1:
        if el in set2:
            result.add(el)

    return result

def diff(set1: set, set2: set) -> set:
    result = set()
    for el in set1:
        if el not in set2:
            result.add(el)

    return result

def symmetrical_diff(set1: set, set2: set) -> set:
    return diff(set1, set2).union(diff(set2, set1)) #from our funcs 
