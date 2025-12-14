print('types of trinagle')
side1 = int(input('enter the side1: '))
side2 = int(input('enter the side2: '))
side3 = int(input('enter the side3: '))

if side1 == side2 == side3:
    print('it is an equilateral triangle')

elif side1 == side2 != side3 or side1 != side2 == side3:
    print('it is n isosceles triangle')

else: 
    print('it is an scalene triangle')