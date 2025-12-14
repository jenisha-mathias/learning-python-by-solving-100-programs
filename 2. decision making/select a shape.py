
print('suqare\ntriangle')
shape = input('enter a shape: ').upper()



if shape == 'SQUARE':
    length = float(input('enter the length of a side: '))
    area = length ** 2
    print(f' area of the {shape} is {area}')

elif shape == 'TRIANGLE':
    base = float(input('enter the base: '))
    height = float(input('enter the height: '))
    area = 1/2 * base * height 
    print(f' area of the {shape} is {area}')

else:
    print('error message')