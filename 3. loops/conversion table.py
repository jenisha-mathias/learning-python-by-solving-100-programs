# celsius = 0
# multiple = 5

# for elements in range(multiple):
#     convert_cel = int(input('enter celsius: '))
#     conversion = convert_cel * 9/5 + 32
#     fahrenheit = conversion
#     print(fahrenheit)
#     multiple += 1

for celsius in range(0,101,5):
    fah = celsius * 9/5 + 32
    print(f'{celsius} degree celsius is {fah} degree fahrenheit')