#present_age = 24
#In_5_years = present_age + 5
#print('In 5 years, I will be', In_5_years)

# remainder = 10 % 12
# print(remainder)

# print(10//12)

from datetime import date
dob = date(1995, 11, 17)
today = date.today()

years = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    years -= 1 

last_birthday_year = today.year if (today.month, today.day)>= (dob.month, dob.day) else today.year -1
last_birthday = date(last_birthday_year, dob.month, dob.day)

from calendar import monthrange
months = 0
temp = last_birthday
while True: 
    next_month_year = temp.year + (temp.month // 12)
    next_month_month = (temp.month % 12) + 1

    last_day_next_month = monthrange(next_month_year, next_month_month) [1]
    same_day = min(temp.day, last_day_next_month)
    candidate = date(next_month_year, next_month_month, same_day)
    if candidate <= today:
        months += 1 
        temp = candidate 
    else:
        break
days = (today - temp).days

print(f"you are {years}years, {months} months and {days} days old")


