year = int(input('enter ayear: '))
is_leap = False

if year % 4 == 0:
    is_leap = True
    if year % 100 ==0:
        is_leap = False
        if year % 400 ==0:
            is_leap = True
else:
    is_leap = False

if is_leap == True:
    print(f'year {year} is a leap year')
else:
    print(f'year {year} is not a leap year')