date = int(input('enter the date: '))
month = (input('enter the month:')).strip().lower()

if date == 25 and month == 'december' :
     print('it is a christmas.')
elif date == 1 and month == 'january':
     print('it is a new year.')
elif date == 31 and month == 'october' :
     print('it is a halloween') 
else: 
     print('it is not a holiday')


