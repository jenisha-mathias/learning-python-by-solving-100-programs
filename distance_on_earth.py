import math
math.pi
math.acos
math.sin
math.cos
math.radians

lat1 = float(input('enter latitude 1: '))
long1 = float(input('enter longitude 1: '))
lat2 = float(input('enter latitude 2: '))
long2 = float(input('enter longitude 2: '))

# convert to radians
lat1_in_radians = lat1 *math.pi / 180
long1_in_radians = long1 * math.pi/180
lat2_in_radians = lat2 *math.pi / 180
long2_in_radians = long2 * math.pi/180

# distance calculations
distance = 6371.01 * math.acos(math.sin(lat1_in_radians) * math.sin(lat2_in_radians) + math.cos(lat1_in_radians) * math.cos(lat2_in_radians) * math.cos(long1_in_radians - long2_in_radians))
print(f'The distance between the points is {distance} km')