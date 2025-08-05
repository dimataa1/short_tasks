# for i in range(1, 101):
#     print({3: 'git', 5: 'hub', 8: 'github'}.get((i % 3 == 0) * 3, '') + ((i % 5 == 0) * 'hub') or i)


# """
# true = 1
# false = 0
# """

# pattern = [
#     None, None, 'git', None, 'hub', 'git', None, None, 'git', 'hub',
#     None, 'git', None, None, 'github'
# ]

# for i in range(1, 101):
#     print(pattern[(i - 1) % 15] or i)



# pattern = [
#     1, 2, 'git', 4, 'hub', 'git', 7, 8, 'git', 'hub', 11, 'git', 13, 14, 'github'
# ]

# for i in range(100):
#     val = pattern[i % 15]
#     print(val if isinstance(val, str) else i + 1)




# def print_1_to_100_optimized():
#     # pattern which is followed every 15 nums
#     pattern = [
#         1, 2, "git", 4, "hub", "git", 7, 8, "git", "hub", 11, "git", 13, 14, "github"
#     ]
    
#     blocks = 100 // 15 # number of loops, how many times does 15 fit in 100
#     remainder = 100 % 15 
    
#     for b in range(blocks):
#         offset = b * 15
#         for x in pattern:
#             if isinstance(x, int):
#                 print(x + offset)
#             else:
#                 print(x)
    
#     # Отпечатваме остатъка
#     offset = blocks * 15
#     for i in range(remainder):
#         x = pattern[i]
#         if isinstance(x, int):
#             print(x + offset)
#         else:
#             print(x)

# print_1_to_100_optimized()
import re
from datetime import date

print(re.sub(r'\s+', '', 's d c'))

date()
