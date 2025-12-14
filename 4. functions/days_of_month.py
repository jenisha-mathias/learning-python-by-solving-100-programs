def is_leap_year(year):
    return year%4 == 0 and (year%100 != 0 or year%400 == 0)

def which_month(month, year):
    if month in [1,3,5,7,8,10,12]:
        days = 31 
    elif month in [4,6,9,11]:
        days = 30
    elif month == 2:
        days = 29 if is_leap_year(year) else 28
    return days
print(which_month(2, 2000))   

