
def days_between_dates(date1: str, date2: str) -> int:
    def is_leap_year(year: int) -> bool:
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(month: int, year: int) -> int:
        days_in_month = [31, 28, 31, 30, 31, 30, 
                     31, 31, 30, 31, 30, 31]

        if is_leap_year(year):
            days_in_month[1] = 29  # February has 29 days in leap years

        return days_in_month[month - 1]

    def is_valid_date(date: str) -> bool:
        try:
            day, month, year = map(int, date.split('-'))
            if not (1 <= month <= 12):
                return False
            if not (1 <= day <= days_in_month(month, year)):
                return False
            return True
        except:
            return False

    def days_from_start_of_year(date: str) -> int:
        day, month, year = map(int, date.split('-'))
        total = day
        for m in range(1, month):
            total += days_in_month(m, year)
        return total

    def total_days_since_year_zero(date: str) -> int:
        day, month, year = map(int, date.split('-'))
        total = 0
        for y in range(0, year):
            total += 366 if is_leap_year(y) else 365
        total += days_from_start_of_year(date)
        return total

    if not (is_valid_date(date1) and is_valid_date(date2)):
        raise ValueError("Invalid date(s) provided")

    return total_days_since_year_zero(date2) - total_days_since_year_zero(date1)

print(days_between_dates("11-06-2021", "12-06-2021"))  # 1
print(days_between_dates("1-01-2021", "1-02-2021"))    # 31
print(days_between_dates("1-01-2020", "1-01-2021"))    # 366 (2020 is leap year)
print(days_between_dates("31-12-2019", "1-01-2020"))   # 1

#->
def days_between_dates_2(date1: str, date2: str) -> int:
    def is_leap_year(y):
        return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

    def days_in_month(m, y):
        days_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if is_leap_year(y):
            days_in_months[1] = 29
        return days_in_months[m - 1]

    def days_passed_in_year(d, m, y):
        days = 0
        for month in range(1, m):
            days += days_in_month(month, y)
        days += d
        return days

    def days_remaining_in_year(d, m, y):
        total_days = 366 if is_leap_year(y) else 365
        return total_days - days_passed_in_year(d, m, y)

    d1, m1, y1 = map(int, date1.split('-'))
    d2, m2, y2 = map(int, date2.split('-'))

    # If same year, just subtract days_passed
    if y1 == y2:
        return abs(days_passed_in_year(d2, m2, y2) - days_passed_in_year(d1, m1, y1))

    # Days remaining in first year after date1
    days_first_year = days_remaining_in_year(d1, m1, y1)
    # Days passed in last year up to date2
    days_last_year = days_passed_in_year(d2, m2, y2)

    # Days in full years between
    days_between_years = 0
    for year in range(y1 + 1, y2):
        days_between_years += 366 if is_leap_year(year) else 365

    total_days = days_first_year + days_between_years + days_last_year
    return total_days

print(days_between_dates_2("11-06-2021", "12-06-2021"))  # 1
print(days_between_dates_2("1-01-2021", "1-02-2021"))    # 31
print(days_between_dates_2("1-01-2020", "1-01-2021"))    # 366 (2020 is leap year)
print(days_between_dates_2("31-12-2019", "1-01-2020"))   # 1


def  days_between_dates_3(date1: str, date2: str) -> int:
    def is_leap_year(y):
        return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)

    def days_in_month(m, y):
        days_in_months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if is_leap_year(y):
            days_in_months[1] = 29
        return days_in_months[m - 1]
    
    
    d1, m1, y1 = map(int, date1.split('-'))
    d2, m2, y2 = map(int, date2.split('-'))

    if m1 == m2:
        return d2 - d1
    
    firts_days = days_in_month(m1, y1) -d1

    total_days = firts_days + d2

    days_first_year = days_in_month(m1, y1) - d1
    for month in range(m1 + 1, 13):
        days_first_year += days_in_month(month, y1)

    return total_days

print(days_between_dates_3("11-06-2021", "12-06-2021"))  # 1
print(days_between_dates_3("1-01-2021", "1-02-2021"))    # 31
