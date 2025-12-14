total_cash = 28.22
paid_cash = 30.00
change = (paid_cash - total_cash) * 100
print(round(change))
c_1c = 1
c_5c = 5
c_10c = 10
c_25c = 25
c_50c = 50
c_1d = 100

print(f'{change//c_1d :.0f} x $1')
change = change % c_1d

print(f'{change//c_50c :.0f} x 50c')
change = change % c_50c

print(f'{change//c_25c :.0f} x 25c')
change = change % c_25c

print(f'{change//c_10c :.0f} x 10c')
change = change % c_10c

print(f'{change//c_5c :.0f} x 5c')
change = change % c_5c  
  
print(f'{change//c_1c :.0f} x 1c')







