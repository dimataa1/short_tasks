def day_of_week_zeller(date_str):
    """
    Returns the day of the week using Zeller's Congruence algorithm.
    Input date format: "dd-mm-yyyy"
    Returns: Name of the day (e.g. "Monday")
    """
    parts = date_str.split('-')
    if len(parts) != 3:
        raise ValueError("Date must be in format dd-mm-yyyy.")

    day, month, year = map(int, parts)

    if month < 3:
        month += 12
        year -= 1

    y1 = year // 100       # first 2 digits
    y2 = year % 100        # last 2 digits

    total = day + ((13 * (month + 1)) // 5) + y2 + (y2 // 4) + (y1 // 4) + (5 * y1)
    zeller_day = total % 7

    zeller_to_weekday = {
        0: "Saturday",
        1: "Sunday",
        2: "Monday",
        3: "Tuesday",
        4: "Wednesday",
        5: "Thursday",
        6: "Friday"
    }

    return zeller_to_weekday[zeller_day]


def day_of_week_with_reference(date_str):
    """
    Returns the day of the week based on a known reference date: 01-08-2025 (Friday).
    Input date format: "dd-mm-yyyy"
    Returns: Name of the day (e.g. "Monday")
    """
    #MONTH_DAYS = []

    def is_leap_year(year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    def days_in_month(month, year):
        if month == 2:
            return 29 if is_leap_year(year) else 28
        if month in [4, 6, 9, 11]:
            return 30
        return 31

    def days_since_year_1(day, month, year):
        days = 0
        for y in range(1, year):
            days += 366 if is_leap_year(y) else 365
        for m in range(1, month):
            days += days_in_month(m, year)
        days += day - 1
        return days

    # Reference: 01-08-2025 (Friday = 5)
    ref_day, ref_month, ref_year = 1, 8, 2025
    ref_day_of_week = 5  

    parts = date_str.split('-')
    if len(parts) != 3:
        raise ValueError("Date must be in format dd-mm-yyyy.")
    
    day, month, year = map(int, parts)
    #day = int(parts[0])
    target_days = days_since_year_1(day, month, year)
    ref_days = days_since_year_1(ref_day, ref_month, ref_year)

    day_diff = target_days - ref_days
    result_day_number = ((ref_day_of_week + day_diff - 1) % 7 + 7) % 7 + 1  # Ensures positive modulo

    number_to_weekday = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }

    return number_to_weekday[result_day_number]

print("Zeller 30-11-2021:", day_of_week_zeller("30-11-2021"))         # Tuesday
print("Zeller 01-08-2025:", day_of_week_zeller("01-08-2025"))         # Friday

print("Ref-based 30-11-2021:", day_of_week_with_reference("30-11-2021"))  # Tuesday
print("Ref-based 01-08-2025:", day_of_week_with_reference("01-08-2025"))  # Friday
print("Ref-based 02-08-2025:", day_of_week_with_reference("02-08-2025"))  # Saturday
print("Ref-based 31-07-2025:", day_of_week_with_reference("31-07-2025"))  # Thursday
