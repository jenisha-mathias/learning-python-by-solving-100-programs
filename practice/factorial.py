
#  we'll if its a leap year
def is_leap_year (year): 
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def days_of_month (month, year):
    max_days = 31
    if month in [1,3,5,7,8,10,12] :
        return 31
    elif month in [4,6,9,11]: 
        return 30
    else:
        if is_leap_year(year) : 
            return 29
        else:
            return 28
        
def get_next_date(day, month, year):
    max_days = days_of_month(month, year)
    if day < max_days :
        return (day +1, month, year)
    elif month < 12 :
       return(1, month +1, year)
    else:
        return (1, 1, year+1)
    
    day, month, year = 28, 3, 2024

    next_day, next_month, next_year = get_next_date(day, month, year)
    print(f'next date is: {next_day}-{next_month}-{next_year}') 
    

