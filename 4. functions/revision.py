
# def area_of_surface():
#     length = float(input('enter the length:'))
#     width = float(input('enter the widith:'))
#     area = length * width
#     return area


# print(area_of_surface())

# def  age():
#     your_age = int(input('what isyour age: '))
#     after_5_yrs = your_age + 5
#     return after_5_yrs
# print(age())

# celsius = int(input("Enter your temperature in celsius:"))
# def cel_to_fah(temperature):  
#    fahrenheit = celsius * 9/5 + 32 
#    print(f'{temperature}  degree celsius is equal to {fahrenheit} degree fahrenheit')
# cel_to_fah(20)


# miles = float(input("Enter your distance in miles: "))
# def miles_to_centi(distance):
    
#    centimeters = miles * 160934
#    print(f' {distance} miles is equal to {centimeters} centimeters')
# miles_to_centi()

# def to_fit_in():
#     len = int(input('enter the length:'))
#     product_size = int(input('enter the product size: '))
#     results = (len, product_size)
#     return results

# def calculate():
#     l, p = to_fit_in()
#     to_fit = l // p
#     return to_fit
# print(calculate())

amount = 1000
interest = 0.12
def first(initial_amount):
    first_year = amount + interest
    return first_year
print(f' the first year deposit will be {first(amount):.2f}')

def second(seconday_amount):
    first_year_amount = first(amount)
    second_year = first_year_amount + interest
    return second_year
print(f'the second year deposit will be {second(amount):.2f} ')

def third(last_amount):
    second_year_amount = second(amount)
    third_year = second_year_amount + interest
    return third_year
print(f'the last year deposit will be {third(amount):.2f}') 
    


    
    
    













