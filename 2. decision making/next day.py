print('dd.mm.yyyy')
day = int(input('enter the day: '))
month = int(input('enter the month: '))
year = int(input('enter the year: '))
leap_year = False

if year%4 == 0:
    leap_year = True
    if year%100 == 0:
      leap_year = False
      if year%400 == 0:
       leap_year = True
else:
  leap_year = False

if leap_year == True:
  if (month==1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12) and day ==31:
    month= month + 1
    day = 1
  elif (month==4 or month==6 or month==9 or month==11) and day ==30:
    month += 1
    day = 1
  elif (month == 2) and day ==29:
    month = 3
    day = 1
  else:
    day+=1
  print(f'the next day is {day:02d}:{month:02d}:{year:02d}')
else:
  if (month == 1 or month==3 or month==5 or month==7 or month==8 or month==10 or month==12) and day==31:
   month += 1
   day = 1
  elif month==2 and day ==28:
    month = 3
    day = 1
  elif (month == 4 or month==6 or month==9 or month==11) and day == 30:
    month += 1
    day =1
  else:
    day+=1
    print(f'the next day is {day:02d}:{month:02d}:{year:02d}')

  

   
    
