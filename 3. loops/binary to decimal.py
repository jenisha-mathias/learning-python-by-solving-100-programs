number = input('enter a binary number: ')
count = 1
decimal_num = 0
for digit in number:
    decimal_num += int(digit)*2**(len(number)-count)
    count+=1
print(decimal_num)
    

