# sides = int(input('enter the sides: '))
# x1= int(input('enter first cordinate x valye: '))
# y1= int(input('enter first cordinate y value: '))
# perimeter = 0.0

# for idx in range(1, sides):
#     x2= int(input(f'enter {idx} th x: '))
#     y2= int(input(f'enter {idx} th y: '))
   
#     distance = ((x2 - prev_x)**2 + (y2 - prev_y)**2)**1/2
#     prev_x = x2
#     prev_y = y2
#     print(f"distance at {idx}", distance)
#     perimeter+=distance
    

# print("perimeter: ", perimeter)

perimeter = 0
first_x = int(input('Enter the first x: '))
first_y = int(input('enter the first y: '))
prev_x = first_x
prev_y = first_y

x = input('enter the x coordinates: ')

while x!="":
    x = int(x)
    y = int(input('enter y coordinates: '))  
    
    distance = ((prev_x-x)**2 + (prev_y-y)**2)**1/2
    perimeter+=distance
    
    prev_x = x
    prev_y = y 
    
    x = (input('enter the x coordinate: '))

distance = ((prev_x -first_x)**2 + (prev_y - first_y)**2)**1/2
perimeter+=distance

print(perimeter)