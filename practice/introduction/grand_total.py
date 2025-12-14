meal = 1000

def calculate_tax():
    tax = meal * 0.12
    return tax

def calculate_tip():
    tip = meal * 0.1
    return tip

def total():
   grand_total = meal + calculate_tax() + calculate_tip()
   return grand_total
print(f' meal price: {meal}')
print(f'tax: {calculate_tax()}')
print(f'tip: {calculate_tip()}')
print(f'grand total: {total()}')

