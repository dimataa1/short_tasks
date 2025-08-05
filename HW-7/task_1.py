# UTF-8 required 

# def can_pass(term_record: str) -> bool:
#     '''
#     Check if student can pass to the next term
#     2 x 'О' = fail
#     3 x 'З' in a row = fail
#     else he/she passes
#     (easiest solution)
#     '''

#     if not isinstance(term_record, str):
#         raise ValueError("Input must be a string")

#     if any(r not in "ПОЗ" for r in term_record):
#         raise ValueError("Invalid characters found. Only 'П', 'О', and 'З' are allowed.")

#     if term_record.count('О') > 2:
#         return False

#     if 'ЗЗЗ' in term_record:
#         return False

#     return True


# # Tests with expected outputs
# print(can_pass("ППОЗЗП"))   # expected output -> True
# print(can_pass("PPОЗЗЗ"))   # expected output -> False (invalid input)
# print(can_pass("ППООПП"))   # expected output -> True
# print(can_pass("ПППЗЗЗП"))  # expected output -> False
# print(can_pass("ООО"))      # expected output -> False
# print(can_pass(""))         # expected output -> True


def can_pass(term_record: str) -> bool:
    '''
    Check if student can pass to the next term
    2 x 'O' = fail
    3 x 'Z' in a row = fail
    else he/she passes
    (easiest solution)
    '''

    if not isinstance(term_record, str):
        raise ValueError("Input must be a string")

    if any(r not in "POZ" for r in term_record):
        raise ValueError("Invalid characters found. Only 'P', 'O', and 'Z' are allowed.")

    if term_record.count('O') > 2:
        return False

    if 'ZZZ' in term_record:
        return False

    return True


# Tests with expected outputs
print(can_pass("PPOZZP"))   # expected output -> True
print(can_pass("PPOZZZ"))   # expected output -> False
print(can_pass("PPOOPP"))   # expected output -> True
print(can_pass("PPPZZZP"))  # expected output -> False
print(can_pass("OOO"))      # expected output -> False
print(can_pass(""))         # expected output -> True


def can_pass_2(term_record: str) -> bool:
    
    if not isinstance(term_record, str):
        raise ValueError("Input must be a string")

    valid_chars = {'P', 'O', 'Z'}
    absences = 0
    consecutive_lates = 0

    for ch in term_record:
        if ch not in valid_chars:
            raise ValueError("Invalid characters. Only 'P', 'O', and 'Z' are allowed.")
        if ch == 'O':
            absences += 1
            consecutive_lates = 0
            if absences > 2:
                return False
        elif ch == 'Z':
            consecutive_lates += 1
            if consecutive_lates >= 3:
                return False
        else:  # 'P'
            consecutive_lates = 0

    return True

print(can_pass("PPOZZP"))     # True
print(can_pass("PPOZZZ"))     # False
print(can_pass("PPOOPP"))     # True
print(can_pass("PPPZZZP"))    # False
print(can_pass("OOO"))        # False
print(can_pass("PZOPZP"))     # True
print(can_pass(""))           # True        

