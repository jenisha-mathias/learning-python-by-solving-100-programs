from datetime import date
dob = date(1995, 11, 17)
today = date.today()
years = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    years -= 1


month = 0
if (today.month, today.day) == (dob.month, dob.day):
    month = 0
else: 
    if today.month > dob.month:
        month = today.month - dob.month
    else:
        month = 12 - (dob.month - today.month)
        
print(f'you are {years} years and {month} months old')

days = (today - date(today.year, today.month, dob.day)).days
print(f'you are {years} years, {month} months and {days} days old')
