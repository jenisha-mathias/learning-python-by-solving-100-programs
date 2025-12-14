# import random
# result = 0

# while result<=80:
#     num1 = random.randint(1,79)
#     print(num1)
#     num2 = int(input('enter the number>10: '))
#     total = num1+num2
#     print(total)
#     if total == 80:
#         print('gave over')
#         break
# print(result)

import random
num = random.randint(1,99)

sum = 0

while sum!=num:
    digit = int(input('enter the num: '))
    sum+=digit
    print(sum)
    if sum > num:
        sum= 0
        print('sum reset')
     
    