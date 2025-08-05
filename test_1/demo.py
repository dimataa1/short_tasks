arr = [2,1, 1, 2, 3, 1]
unique_numbers = []
first_el = arr[0]
unique_numbers.append(first_el)
last_checked = first_el

for num in arr[1:]:
    if num != last_checked:
        unique_numbers.append(num)
        last_checked = num

print(unique_numbers)  # Изход: [1, 2, 3]


